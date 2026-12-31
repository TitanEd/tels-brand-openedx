"""The design rules of this repository: tokens, contrast, and the size of the style sheets."""

import json
import re

from checks.core import Problem, run

TITLE = "Design tokens and contrast"
FILE = re.compile(r"[\w./-]+\.(?:scss|json|css)")


def check(repo):
    """What scripts/validate-tokens.js finds in the built files, without the known issues of validation/baseline.json."""
    report = json.loads(run(["node", "scripts/validate-tokens.js", "--json"], cwd=repo.root, ok=(0, 1)))
    for point in report["checkpoints"]:
        for found in point["failed"]:
            text = found if isinstance(found, str) else found["message"]
            named = [name for name in FILE.findall(text) if (repo.root / name).is_file()]
            file = named[0] if named else "validation/settings.json"
            yield Problem(file, 1, f"design-{point['id']}", text, f"The rule: {point['title']}.", key=text)
