"""Add, update, list or find applications in a local CSV."""

import argparse
import csv
import json
import os
import sys
import tempfile
import unicodedata
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote, unquote
from uuid import uuid4


COLUMNS = (
    "id", "date_found", "company", "title", "location", "work_mode", "url", "source",
    "ats", "match_score", "status", "date_ready", "date_applied", "resume_file", "folder",
    "next_step", "last_update", "notes", "notion_page_id",
)
STATUSES = (
    "Found", "Tailored", "Ready to submit", "Applied", "Interviewing", "Offer",
    "Rejected", "Withdrawn", "Skipped", "No response",
)


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def read_rows(path):
    try:
        stream = path.open(newline="", encoding="utf-8")
    except FileNotFoundError:
        return []
    with stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError("tracker.csv has an unexpected header")
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError("tracker.csv contains an incomplete or malformed row")
    return rows


def write_rows(path, rows):
    temporary = tempfile.NamedTemporaryFile(mode="w", newline="", encoding="utf-8", dir=path.parent,
                                            delete=False)
    temporary_path = Path(temporary.name)
    try:
        with temporary:
            writer = csv.DictWriter(temporary, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary_path, path)
    finally:
        temporary_path.unlink(missing_ok=True)


def lock_tracker(stream):
    if os.name == "nt":
        import msvcrt
        msvcrt.locking(stream.fileno(), msvcrt.LK_LOCK, 1)
    else:
        import fcntl
        fcntl.flock(stream, fcntl.LOCK_EX)


def find_duplicate(rows, company, req, title=None, location=None):
    employer = normalize(company)
    fallback = None
    for row in rows:
        if normalize(row["company"]) != employer:
            continue
        parts = row["id"].split(":", 2)
        row_req = unquote(parts[2]) if len(parts) == 3 and parts[0] == "req" else ""
        if req and row_req:
            if req == row_req:
                return row
            continue
        if (title is not None and location is not None
                and normalize(row["title"]) == normalize(title)
                and normalize(row["location"]) == normalize(location)):
            fallback = fallback or row
    return fallback


def parse_fields(items):
    fields = {}
    for item in items:
        key, separator, value = item.partition("=")
        if not separator or key not in COLUMNS or key in ("id", "last_update") or key in fields:
            raise ValueError(f"invalid or repeated field {key!r}")
        fields[key] = value.strip()
    if "status" in fields and fields["status"] not in STATUSES:
        raise ValueError("unknown application status")
    return fields


def stamp(row, previous_status, fields):
    now = datetime.now().astimezone()
    row["last_update"] = now.isoformat(timespec="seconds")
    for status, column in (("Ready to submit", "date_ready"), ("Applied", "date_applied")):
        if row["status"] == status != previous_status and not row[column] and column not in fields:
            row[column] = now.date().isoformat()


def mutate(args, path, rows):
    fields = parse_fields(args.fields)
    if args.command == "add":
        for field in ("company", "title", "location"):
            if field not in fields or (field != "location" and not fields[field]):
                raise ValueError(f"add requires {field}=value")
        req = args.req_id.strip()
        duplicate = find_duplicate(rows, fields["company"], req, fields["title"], fields["location"])
        if duplicate is not None:
            return 3, duplicate
        key = uuid4().hex
        row = dict.fromkeys(COLUMNS, "")
        row.update(id=f"req:{key}:{quote(req, safe='')}" if req else f"job:{key}",
                   status="Found", date_found=date.today().isoformat())
        rows.append(row)
    else:
        row = next((row for row in rows if row["id"] == args.id), None)
        if row is None:
            return 1, None
    previous_status = row["status"]
    row.update(fields)
    stamp(row, previous_status, fields)
    write_rows(path, rows)
    return 0, row


def run(args):
    path = args.file.expanduser().resolve()
    if args.command in ("add", "update"):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.with_suffix(path.suffix + ".lock").open("a+b") as lock:
            lock_tracker(lock)
            return mutate(args, path, read_rows(path))

    rows = read_rows(path)
    if args.command == "list":
        return 0, [row for row in rows if args.status is None or row["status"] == args.status]
    if args.id:
        row = next((row for row in rows if row["id"] == args.id), None)
    elif args.company and (args.req_id.strip() or (args.title and args.location is not None)):
        row = find_duplicate(rows, args.company, args.req_id.strip(), args.title, args.location)
    else:
        raise ValueError("find needs --id, or --company with --req-id or --title and --location")
    return (1, None) if row is None else (0, row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=Path.home() / "JobHunt/tracker.csv")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("--req-id", default="")
    add.add_argument("fields", metavar="field=value", nargs="+")
    update = commands.add_parser("update")
    update.add_argument("id")
    update.add_argument("fields", metavar="field=value", nargs="+")
    commands.add_parser("list").add_argument("--status", choices=STATUSES)
    find = commands.add_parser("find")
    find.add_argument("--id")
    find.add_argument("--company")
    find.add_argument("--req-id", default="")
    find.add_argument("--title")
    find.add_argument("--location")
    try:
        code, result = run(parser.parse_args())
    except (OSError, ValueError, csv.Error) as error:
        print(f"tracker: {error}", file=sys.stderr)
        return 2
    if result is not None:
        print(json.dumps(result, ensure_ascii=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
