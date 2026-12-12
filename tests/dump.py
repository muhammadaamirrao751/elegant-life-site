"""Print every calculator's fields, input rules and code as JSON, for the Node tests."""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import toolbox

out = {}
for _, _, items in toolbox.GROUPS:
    for slug, name, desc, what, how, fields, code in items:
        if slug == "bmi-calculator":
            continue  # the BMI tool lives on the home page; this page has no form
        rules = getattr(toolbox, "rules", lambda s, i: {})
        out[slug] = {"code": code, "fields": [
            {"id": i, "label": label, "kind": kind, "value": value, "rules": rules(slug, i) if kind == "number" else {}}
            for i, label, kind, value in fields]}
print(json.dumps(out))
