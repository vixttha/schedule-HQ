"""Private session profile and preflight contract; no host calls or launch authority.

The frozen v1 template and its read-only installer are independent of this
profile. A verified caller is a trust boundary, not proof supplied by JSON.
"""
import hashlib
import json
import re
from datetime import datetime, timedelta, timezone

from schedule_hq.adoption import zone
from schedule_hq.contracts.identity import NAME
from schedule_hq.contracts.paths import unique_paths
from schedule_hq.contracts.validation import SHA, keys, require, safe_text

ROLES = ("development", "handoff", "audit", "verification", "release")
ROLE_NAMES = dict(zip(ROLES, (
    "Continuous Issue Resolution", "Continuous Bug Hunter",
    "Continuous Engineering Auditor", "Continuous Testing and Qualification",
    "Ghost Version Manager",
)))
IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")
STAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
    r"(?:\.[0-9]{1,6})?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])"
)
PROFILE_FIELDS = {
    "schema_version", "profile_kind", "session_id", "repository",
    "repository_id", "baseline_sha", "report_timezone", "mode",
    "conversation_binding", "model", "reasoning_effort", "scope", "tasks",
}
TASK_FIELDS = {"role", "authority", "first_slot", "interval_hours"}
LIVE_BLOCKERS = (
    "LIVE_WRITER_ENFORCEMENT_UNQUALIFIED",
    "LIVE_SHARED_STATE_UNQUALIFIED",
    "LIVE_EXECUTION_ENVIRONMENT_UNQUALIFIED",
    "LIVE_CREDENTIAL_ISOLATION_UNQUALIFIED",
)

def host_timestamp(value):
    """Parse explicit-offset RFC3339 at microsecond precision; never round."""
    require(type(value) is str and STAMP.fullmatch(value) is not None,
            "invalid host timestamp")
    require(not value.endswith("-00:00"), "unknown UTC offset")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except (ValueError, OverflowError):
        raise ValueError("invalid host timestamp") from None

def utc_text(value):
    return value.isoformat().replace("+00:00", "Z")

def identifier(value):
    return type(value) is str and IDENT.fullmatch(value) is not None

def positive(value):
    return type(value) is int and 1 <= value <= 9007199254740991

def authority(mode, role):
    return "write-if-authorized" if mode == "engineering" and role == "development" else "read-only"

def validate_profile(profile):
    keys(profile, PROFILE_FIELDS)
    require(type(profile["schema_version"]) is int and profile["schema_version"] == 1
            and profile["profile_kind"] == "completion-driven", "invalid session profile")
    require(identifier(profile["session_id"]) and identifier(profile["conversation_binding"]),
            "invalid private session binding")
    repo = profile["repository"]
    require(type(repo) is str and NAME.fullmatch(repo) is not None
            and repo != "OWNER/REPO" and repo.split("/")[-1] not in (".", ".."),
            "invalid session repository")
    require(positive(profile["repository_id"]), "invalid repository ID")
    require(type(profile["baseline_sha"]) is str and SHA.fullmatch(profile["baseline_sha"]) is not None,
            "invalid baseline")
    zone(profile["report_timezone"])
    mode = profile["mode"]
    require(type(mode) is str and mode in ("read-only", "engineering"), "invalid session mode")
    require(safe_text(profile["model"]) and profile["model"] != "unknown", "missing model")
    require(profile["reasoning_effort"] in ("none", "minimal", "low", "medium", "high", "xhigh", "max", "ultra"),
            "missing reasoning effort")
    scope = profile["scope"]
    keys(scope, {"issues", "paths", "new_confirmed_defects"})
    issues, paths = scope["issues"], scope["paths"]
    require(type(issues) is list and len(issues) <= 256 and all(positive(i) for i in issues)
            and len(set(issues)) == len(issues), "invalid issue scope")
    require(type(paths) is list and len(paths) <= 256 and all(type(p) is str for p in paths),
            "invalid path scope")
    unique_paths(paths)
    require(type(scope["new_confirmed_defects"]) is bool, "invalid discovery scope")
    if mode == "engineering":
        require(bool(paths) and (bool(issues) or scope["new_confirmed_defects"]),
                "engineering requires explicit eligible scope")
    else:
        require(not paths and not scope["new_confirmed_defects"], "read-only scope cannot authorize writes")
    tasks = profile["tasks"]
    require(type(tasks) is list and len(tasks) == len(ROLES), "five roles required")
    seen = set()
    for task in tasks:
        keys(task, TASK_FIELDS)
        role = task["role"]
        require(type(role) is str and role in ROLES and role not in seen, "invalid role")
        seen.add(role)
        require(task["authority"] == authority(mode, role), "invalid role authority")
        require(type(task["interval_hours"]) is int and task["interval_hours"] == 1,
                "all session roles must be hourly")
        host_timestamp(task["first_slot"])
    return profile

def profile_digest(profile):
    validate_profile(profile)
    # Exact approved private profile bytes (canonical JSON), not a signature.
    raw = json.dumps(profile, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("ascii")).hexdigest()

def task_profile(profile, role):
    validate_profile(profile)
    require(role in ROLES, "unknown role")
    return next(task for task in profile["tasks"] if task["role"] == role)

def session_slots(profile, role, start, end):
    """Half-open UTC query window; no deadline or implicit activation."""
    anchor = host_timestamp(task_profile(profile, role)["first_slot"])
    a, b = host_timestamp(start), host_timestamp(end)
    require(a <= b and b - a <= timedelta(days=7), "invalid bounded window")
    hour = timedelta(hours=1)
    elapsed = a - anchor
    count = max(0, elapsed // hour)
    try:
        current = anchor + count * hour
        if current < a:
            current += hour
        result = []
        while current < b:
            result.append(utc_text(current))
            # Avoid overflow at the maximum datetime.
            if b - current <= hour:
                break
            current += hour
        return result
    except OverflowError:
        raise ValueError("invalid bounded window") from None

def is_session_slot(profile, role, value):
    anchor = host_timestamp(task_profile(profile, role)["first_slot"])
    delta = host_timestamp(value) - anchor
    return delta >= timedelta(0) and delta % timedelta(hours=1) == timedelta(0)

def preflight(profile, observation=None, *, source_verified=False):
    """Evaluate verified readback, not a host adapter or permission grant.

    Before activation, all five staged tasks must be disabled. Only trusted
    caller-supplied provenance can make a read-only profile ready for separate
    owner-controlled activation. This batch cannot qualify productive launch.
    """
    validate_profile(profile)
    blocked = []
    if source_verified is not True or type(observation) is not dict:
        blocked.append("AUTHENTICATED_READBACK_UNAVAILABLE")
    else:
        expected = {"repository", "repository_id", "baseline_sha",
                    "approved_profile_digest", "tasks"}
        if set(observation) != expected:
            blocked.append("READBACK_INCOMPLETE")
        else:
            if (observation["repository"] != profile["repository"]
                    or not positive(observation["repository_id"])
                    or observation["repository_id"] != profile["repository_id"]):
                blocked.append("REPOSITORY_MISMATCH")
            if observation["baseline_sha"] != profile["baseline_sha"]:
                blocked.append("BASELINE_MISMATCH")
            if observation["approved_profile_digest"] != profile_digest(profile):
                blocked.append("APPROVAL_UNVERIFIED_OR_STALE")
            tasks = observation["tasks"]
            fields = TASK_FIELDS | {"host_task_id", "enabled", "thread_mode",
                                    "conversation_binding", "model", "reasoning_effort"}
            if (type(tasks) is not list or len(tasks) != len(ROLES)
                    or any(type(t) is not dict or set(t) != fields for t in tasks)):
                blocked.append("TASK_READBACK_INCOMPLETE")
            else:
                roles, host_ids = set(), set()
                for task in tasks:
                    role, host_id = task["role"], task["host_task_id"]
                    if (type(role) is not str or role not in ROLES or role in roles
                            or not identifier(host_id) or host_id in host_ids):
                        blocked.append("TASK_IDENTITY_MISMATCH")
                        continue
                    roles.add(role)
                    host_ids.add(host_id)
                    expected_task = task_profile(profile, role)
                    try:
                        schedule_ok = (type(task["interval_hours"]) is int
                                       and task["interval_hours"] == 1
                                       and host_timestamp(task["first_slot"])
                                       == host_timestamp(expected_task["first_slot"]))
                    except ValueError:
                        schedule_ok = False
                    if not schedule_ok:
                        blocked.append("CADENCE_MISMATCH")
                    if task["authority"] != expected_task["authority"]:
                        blocked.append("AUTHORITY_MISMATCH")
                    if task["enabled"] is not False:
                        blocked.append("TASK_NOT_STAGED_DISABLED")
                    if (task["thread_mode"] != "existing_chat"
                            or task["conversation_binding"] != profile["conversation_binding"]):
                        blocked.append("CONVERSATION_MISMATCH")
                    if (task["model"] != profile["model"]
                            or task["reasoning_effort"] != profile["reasoning_effort"]):
                        blocked.append("MODEL_OR_EFFORT_UNVERIFIED")
    if profile["mode"] == "engineering":
        blocked.extend(LIVE_BLOCKERS)
    blocked = list(dict.fromkeys(blocked))
    return {"decision": "BLOCKED" if blocked else "READY_READ_ONLY",
            "blockers": blocked, "activation_performed": False,
            "engineering_authorized": False}
