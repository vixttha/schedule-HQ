"""Read-only response classification; no network or credentials inside the policy."""
from schedule_hq.contracts.identity import same_repository
def classify_response(status,body,expected_repository_id,*,authenticated=False):
    if authenticated is not True or type(status) is not int:return "UNVERIFIED"
    if status==429:return "RATE LIMITED"
    if status in (401,403):return "ACCESS UNVERIFIED"
    if status==404:return "NOT OBSERVED"
    if 500<=status<=599:return "UNAVAILABLE"
    if status!=200:return "UNVERIFIED"
    if type(body) is not dict or type(body.get("id")) is not int or type(body.get("full_name")) is not str:return "MALFORMED"
    return "VERIFIED IDENTITY" if same_repository(expected_repository_id,body,observation_verified=True) else "IDENTITY MISMATCH"


# Separate private session evidence; the v1 receipt parser is unchanged.
from schedule_hq.session import (
    host_timestamp, identifier, is_session_slot, positive, utc_text, validate_profile,
)
from schedule_hq.contracts.validation import keys, require

SESSION_EVENT_FIELDS = {
    "session_id", "repository_id", "role", "provider", "run_id", "attempt",
    "sequence", "observed_at", "scheduled_at", "started_at", "completed_at",
    "recorded_status",
}
SESSION_RUN_STATUS = ("in_progress", "completed", "failed", "no_update")

def normalize_session_observation(profile, observation, *, source_verified=False):
    """Normalize an independently authenticated caller's observation.

    A caller must establish task/session association and actual provenance;
    this function does not authenticate a JSON payload or call a live host.
    No scheduler outcome is an engineering or delivery acknowledgment.
    """
    require(source_verified is True, "unverified session observation")
    validate_profile(profile)
    keys(observation, SESSION_EVENT_FIELDS)
    e = observation
    require(e["session_id"] == profile["session_id"]
            and positive(e["repository_id"])
            and e["repository_id"] == profile["repository_id"], "session observation scope mismatch")
    require(identifier(e["provider"]) and identifier(e["run_id"])
            and positive(e["attempt"]) and positive(e["sequence"]), "invalid run identity")
    require(type(e["role"]) is str and is_session_slot(profile, e["role"], e["scheduled_at"]),
            "observation not in approved schedule")
    status = e["recorded_status"]
    require(type(status) is str and status in SESSION_RUN_STATUS, "invalid host run status")
    observed, scheduled = host_timestamp(e["observed_at"]), host_timestamp(e["scheduled_at"])
    started = host_timestamp(e["started_at"])
    completed = None if e["completed_at"] is None else host_timestamp(e["completed_at"])
    require(started <= observed, "execution after observation")
    require((status == "in_progress") == (completed is None), "run status/interval mismatch")
    if completed is not None:
        require(started <= completed <= observed, "invalid completion interval")
    # Equivalent offsets normalize to exactly the same instant. No fractional
    # seconds are rounded or discarded; source bytes belong to private ingress.
    return e | {"observed_at": utc_text(observed), "scheduled_at": utc_text(scheduled),
                "started_at": utc_text(started),
                "completed_at": None if completed is None else utc_text(completed)}
