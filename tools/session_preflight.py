"""Inspect a private session profile without authenticating a host or activating tasks."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from schedule_hq.contracts.validation import bad_constant, unique
from schedule_hq.session import preflight

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path, help="private session profile JSON")
    args = parser.parse_args(argv)
    try:
        with args.profile.open("rb") as f:
            raw = f.read(65537)
        if len(raw) > 65536:
            raise ValueError("profile too large")
        profile = json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=bad_constant)
        result = preflight(profile)
    except (OSError, ValueError, TypeError, OverflowError, RecursionError):
        print("BLOCKED: invalid or unavailable private session profile")
        return 2
    print(json.dumps(result, sort_keys=True))
    return 1 if result["decision"] == "BLOCKED" else 0

if __name__ == "__main__":
    raise SystemExit(main())
