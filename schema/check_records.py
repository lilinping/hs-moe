"""Check the bundled HS-MoE schemas and examples, or one local record."""

import argparse
import json
from pathlib import Path
import sys

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("Install jsonschema[format-nongpl] version 4.18 or later in the 4.x series.")


HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validator(version):
    contract = read(HERE / f"data_contract_{version}.json")
    Draft202012Validator.check_schema(contract)
    checker = Draft202012Validator.FORMAT_CHECKER
    if "date-time" not in checker.checkers:
        raise RuntimeError("Install jsonschema[format-nongpl] to check date-time fields.")
    return Draft202012Validator(contract, format_checker=checker)


def check_examples():
    legacy = validator("mvp")
    current = validator("v45")
    fixture = read(HERE / "example_record_v45.json")
    if not legacy.is_valid(read(HERE / "example_record.json")) or not current.is_valid(fixture):
        raise RuntimeError("A bundled example violates its data contract.")
    print("v4.4 and v4.5 examples passed their own schemas")
    outcome = fixture["path"]["outcome"]
    print(f'{fixture["record_kind"]} {fixture["protocol"]["version"]} {fixture["path"]["hypothesis"]}')
    print(outcome["stop_reason"], outcome["primary_metric_value"])

    # Change only the label in memory. Keep the sample on disk unchanged.
    errors = current.iter_errors({**fixture, "record_kind": "run"})
    fields = sorted({".".join(map(str, e.absolute_path)) for e in errors})
    if fields != ["data.authorization", "data.data_hash", "data.license", "data.snapshot",
                  "protocol.fixed_revisions.code"]:
        raise RuntimeError("Unexpected result for the fixture relabeled as a run.")
    print("Relabeled run rejected on 5 fields")
    print(*fields, sep="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", nargs="?", type=Path, help="Check a local file instead of the examples.")
    parser.add_argument("--legacy", action="store_true", help="Use the v4.4 contract for a local file.")
    args = parser.parse_args()
    if args.legacy and args.record is None:
        parser.error("--legacy requires a record")
    try:
        if args.record is None:
            check_examples()
        else:
            errors = validator("mvp" if args.legacy else "v45").iter_errors(read(args.record))
            count = sum(1 for _ in errors)
            if count:
                print(f"Schema errors found: {count}", file=sys.stderr)
                return 1
            print("Record matches the schema. Experimental results remain unverified.")
    except (OSError, ValueError):
        parser.error("Cannot read the record or schema as UTF-8 JSON.")
    except RuntimeError as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
