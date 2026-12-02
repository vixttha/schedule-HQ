"""Reconcile bounded nominal slots against scoped observations, never infer failures."""
from datetime import timedelta
from schedule_hq.contracts.validation import require,timestamp
from schedule_hq.history.events import validate_event,event_key,event_digest,check_run_slot
from schedule_hq.policy.scheduling import slots,observed_state

def reconcile(events,*,repository_id,installation,provider,task,start,end,now,grace,
              history_complete=False,simulation=False,source_verified=False):
    require(type(grace) is int and 0<=grace<=86400,"invalid grace")
    require(type(history_complete) is bool and type(simulation) is bool and type(source_verified) is bool,"invalid source flags")
    require(type(repository_id) is int and repository_id>0,"invalid repository")
    n=timestamp(now);expected=slots(task,start,end)
    scope=(repository_id,installation)
    unique={}
    for e in events:
        validate_event(e)
        require((e["repository_id"],e["installation"])==scope,"observation scope mismatch")
        if e["provider"]!=provider or e["receipt"]["task_id"]!=task:continue
        require(timestamp(e["observed_at"])<=n,"future observation")
        k=event_key(e)
        require(k not in unique or event_digest(unique[k])==event_digest(e),"conflicting observation")
        unique[k]=e
    byslot={};run_slots={}
    for e in unique.values():
        if simulation:
            if e["provenance"]!="synthetic":continue
        elif not source_verified or e["provenance"]!="authenticated":continue
        check_run_slot(e,run_slots)
        s=e["receipt"]["scheduled_at"]
        if s not in expected:continue
        runs=byslot.setdefault(s,{})
        runs.setdefault((e["run_id"],e["attempt"]),[]).append(e)
    result=[]
    complete=history_complete and (simulation or source_verified)
    for s in expected:
        runs=byslot.get(s,{})
        latest=[]
        for history in runs.values():
            history.sort(key=lambda e:e["sequence"])
            for a,b in zip(history,history[1:]):
                require(timestamp(a["observed_at"])<=timestamp(b["observed_at"]),"out-of-order source sequence")
                ra,rb=a["receipt"],b["receipt"]
                for key in ("started_at","completed_at"):
                    require(ra[key] is None or ra[key]==rb[key],"execution timestamp changed")
            latest.append(history[-1])
        if len(latest)>1:
            result.append({"scheduled_at":s,"state":"MULTIPLE OBSERVED","timing":"UNKNOWN","attempts":len(latest),"scope":"synthetic" if simulation else "authenticated observation"})
        elif latest:
            r=latest[0]["receipt"]
            state=observed_state(s,r["started_at"],r["completed_at"],now,grace)
            timing="UNKNOWN"
            if r["started_at"] is not None:
                delta=timestamp(r["started_at"])-timestamp(s)
                timing="EARLY" if delta<timedelta(0) else "LATE" if delta>timedelta(seconds=grace) else "ON TIME"
            if state=="NOT OBSERVED" and not complete:state="UNKNOWN"
            result.append({"scheduled_at":s,"state":state,"timing":timing,"attempts":1,"scope":"synthetic" if simulation else "authenticated observation"})
        else:
            state=observed_state(s,None,None,now,grace) if complete else "UNKNOWN"
            result.append({"scheduled_at":s,"state":state,"timing":"UNKNOWN","attempts":0,"scope":"synthetic" if simulation else "coverage observation"})
    return result


# Session profile reconciliation is separate from the frozen v1 template.
from schedule_hq.adapters.observation import normalize_session_observation
from schedule_hq.session import host_timestamp, session_slots, validate_profile

def reconcile_session(profile, observations, *, role, start, end, now, grace=0,
                      source_verified=False, history_complete=False):
    """Reconcile actual hourly session slots; no engineering/host capability proof.

    Inputs and returned timestamps are private; callers must not publish IDs
    or raw observations. Complete history requires independently verified
    coverage, not merely a latest-result listing.
    """
    validate_profile(profile)
    require(type(grace) is int and 0 <= grace <= 86400, "invalid grace")
    require(type(source_verified) is bool and type(history_complete) is bool, "invalid source flags")
    expected = session_slots(profile, role, start, end)
    n = host_timestamp(now)
    unique, run_slots = {}, {}
    if source_verified:
        for raw in observations:
            e = normalize_session_observation(profile, raw, source_verified=True)
            require(host_timestamp(e["observed_at"]) <= n, "future observation")
            key = (e["role"], e["provider"], e["run_id"])
            slot = e["scheduled_at"]
            require(key not in run_slots or run_slots[key] == slot, "contradictory host run slot")
            run_slots[key] = slot
            event_key = key + (e["attempt"], e["sequence"])
            require(event_key not in unique or unique[event_key] == e, "conflicting observation")
            unique[event_key] = e
    byrun = {}
    for key, e in unique.items():
        byrun.setdefault(key[:-1], []).append(e)
    byslot = {}
    for history in byrun.values():
        history.sort(key=lambda e: e["sequence"])
        for a, b in zip(history, history[1:]):
            require(host_timestamp(a["observed_at"]) <= host_timestamp(b["observed_at"]),
                    "out-of-order source sequence")
            require(a["started_at"] == b["started_at"], "execution start changed")
            if a["completed_at"] is not None:
                require(a["completed_at"] == b["completed_at"]
                        and a["recorded_status"] == b["recorded_status"], "terminal observation changed")
        latest = history[-1]
        if latest["role"] == role:
            byslot.setdefault(latest["scheduled_at"], []).append(latest)
    result = []
    for slot in expected:
        runs = byslot.get(slot, [])
        if len(runs) > 1:
            status, timing = "MULTIPLE OBSERVED", "UNKNOWN"
        elif runs:
            e = runs[0]
            status = e["recorded_status"].upper()
            delta = host_timestamp(e["started_at"]) - host_timestamp(slot)
            timing = "EARLY" if delta < timedelta(0) else "LATE" if delta > timedelta(seconds=grace) else "ON TIME"
        else:
            status = ("NOT OBSERVED" if n > host_timestamp(slot) + timedelta(seconds=grace)
                      else "PENDING") if source_verified and history_complete else "UNKNOWN"
            timing = "UNKNOWN"
        result.append({"scheduled_at": slot, "scheduler_status": status,
                       "timing": timing, "attempts": len(runs),
                       "engineering_status": "UNVERIFIED", "delivery_status": "UNKNOWN"})
    return result
