"""The files in dist/ are what "make build" writes: our sites load them from this repository."""

import json

from checks.core import Problem, run

TITLE = "Built files are up to date"
FIX = "Run 'make build' and commit dist/ together with its source."


def check(repo):
    """Files in dist/ that differ from the committed ones. The build has run in this folder before."""
    committed = run(["git", "ls-tree", "-r", "--name-only", "HEAD", "dist"], cwd=repo.root).splitlines()
    listed = run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "dist"], cwd=repo.root).splitlines()
    built = [path for path in listed if (repo.root / path).is_file()]
    for path in sorted(set(committed) | set(built)):
        if path not in committed:
            yield Problem(path, 1, "not-built", "The build writes this file, but it is not committed.", FIX, key=path)
        elif path not in built:
            yield Problem(path, 1, "not-built", "The build does not write this file.", "Remove it.", key=path)
        elif not _same(repo.root, path):
            yield Problem(
                path, 1, "not-built", "The build writes something else than what is committed.", FIX, key=path
            )


def _same(root, path):
    before = run(["git", "rev-parse", f"HEAD:{path}"], cwd=root).strip()
    if before == run(["git", "hash-object", "--no-filters", path], cwd=root).strip():
        return True
    if path.endswith(".json"):  # the order of the names changes with every build
        return json.loads(run(["git", "show", f"HEAD:{path}"], cwd=root)) == json.loads((root / path).read_text())
    return False
