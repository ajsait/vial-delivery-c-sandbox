#!/bin/sh
# CI rule (added in December): every new test needs a docstring that starts with "Requirement:",
# naming the requirement it covers.
set -eu
base=${GITHUB_BASE_REF:-main}
git fetch -q origin "$base"
fail=0
for f in $(git diff --name-only --diff-filter=AM "origin/$base...HEAD" -- 'tests/*.py'); do
  names=$(git diff -U0 "origin/$base...HEAD" -- "$f" | sed -n -E 's/^\+[[:space:]]*def (test_[A-Za-z0-9_]+).*/\1/p' | tr '\n' ' ')
  [ -n "$names" ] || continue
  python3 - "$f" "$names" <<'PY' || fail=1
import ast, sys
path, names = sys.argv[1], set(sys.argv[2].split())
bad = [f"{path}:{n.lineno} {n.name}" for n in ast.walk(ast.parse(open(path).read()))
       if isinstance(n, ast.FunctionDef) and n.name in names and not (ast.get_docstring(n) or "").startswith("Requirement:")]
for b in bad:
    print(f"error: {b}: new tests need a docstring starting with 'Requirement:'", file=sys.stderr)
sys.exit(1 if bad else 0)
PY
done
[ $fail -eq 0 ] && echo "new tests document their requirement"
exit $fail
