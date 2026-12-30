"""Compare the same parsed JSON and failures as the Rust runner."""
import json
from pathlib import Path
import dc_lang as dc

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def normalize(value):
    seen = set()

    def visit(node):
        if isinstance(node, dict):
            if type(node.get("type")) is int:
                component_id = node.pop("id")
                if type(component_id) is not int or component_id <= 0 or component_id in seen:
                    raise ValueError(f"Invalid component ID {component_id}")
                seen.add(component_id)
            for child in node.values():
                visit(child)
        elif isinstance(node, list):
            for child in node:
                visit(child)

    visit(value)
    return json.dumps(value, sort_keys=True, ensure_ascii=False)


for path in sorted((ROOT / "templates").glob("*.dc")):
    name = path.stem
    payload = dc.TemplateFile(path).render(name, read(f"input/{name}.json"))
    if normalize(payload) != normalize(read(f"expected/{name}.json")):
        raise AssertionError(name)
    source = dc.import_file(ROOT / "expected" / (name + ".json"))
    imported = dc.compile(source).render("Imported")
    assert normalize(imported) == normalize(read(f"expected/{name}.json"))
    print(name, "OK")

for case in read("errors.json"):
    name = case["template"]
    try:
        dc.TemplateFile(ROOT / f"templates/{name}.dc").render(name, case["input"])
    except dc.RenderError as error:
        if str(error) != case["error"]:
            raise
        print(name, error, "OK")
    else:
        raise AssertionError(case)
