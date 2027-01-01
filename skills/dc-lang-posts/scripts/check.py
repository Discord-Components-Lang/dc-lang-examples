"""Compile one self-contained message and verify local attachment references."""
import argparse
import json
from pathlib import Path

import dc_lang as dc


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def verify(source, name, params, directory):
    payload = dc.compile(source).render(name, params)
    names = []
    for node in walk(payload):
        url = node.get("url")
        if not isinstance(url, str) or not url.startswith("attachment://"):
            continue
        filename = url.removeprefix("attachment://")
        if not filename or filename in (".", "..") or any(c in filename for c in "/\\"):
            raise ValueError(f"Expected a bare attachment filename: {filename!r}")
        path = directory / filename
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing, empty or linked attachment: {filename!r}")
        if filename not in names:
            names.append(filename)
    return {"payload": payload, "files": names}


def comparable(payload):
    copy = json.loads(json.dumps(payload))
    for node in walk(copy):
        if type(node.get("type")) is int:
            node.pop("id", None)
    return copy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("name", nargs="?", default="Imported")
    parser.add_argument("--params", type=Path)
    parser.add_argument("--files", type=Path)
    parser.add_argument("--import-to", type=Path, help="Convert JSON into a new .dc file")
    args = parser.parse_args()
    source = args.source.read_text(encoding="utf-8")
    params = json.loads(args.params.read_text(encoding="utf-8")) if args.params else {}
    if args.import_to:
        original = json.loads(source)
        source = dc.import_json(source)
    result = verify(source, args.name, params, args.files or args.source.parent)
    if args.import_to:
        if comparable(original) != comparable(result["payload"]):
            raise ValueError("Rendered JSON differs beyond generated component IDs")
        with args.import_to.open("x", encoding="utf-8") as output:
            output.write(source)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
