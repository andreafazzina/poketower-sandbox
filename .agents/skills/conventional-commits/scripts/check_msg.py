"""Check a commit message against the Conventional Commits rules of this repo.

Usage: python3 check_msg.py "<message>"   (or pipe the message on stdin)
Exit code 0 and "OK" when valid; 1 and one line per problem otherwise.
"""

import re
import sys

TYPES = ("feat", "fix", "refactor", "test", "docs", "build", "ci", "chore", "perf", "style")
HEADER = re.compile(rf"^(?:{'|'.join(TYPES)})(?:\([a-z0-9-]+\))?!?: \S")
MAX_LEN = 72


def problems(message: str) -> list[str]:
    lines = message.strip("\n").splitlines()
    if not lines:
        return ["empty message"]
    header = lines[0]
    found: list[str] = []
    if not HEADER.match(header):
        found.append(f"header must look like 'type(scope): summary', type in {TYPES}")
    if len(header) > MAX_LEN:
        found.append(f"header is {len(header)} chars, max {MAX_LEN}")
    if header.endswith("."):
        found.append("header must not end with a period")
    if len(lines) > 1 and lines[1].strip():
        found.append("leave a blank line between header and body")
    found += [
        f"body line {i} is over {MAX_LEN} chars"
        for i, line in enumerate(lines[2:], 3)
        if len(line) > MAX_LEN
    ]
    return found


def main() -> int:
    message = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    found = problems(message)
    print("\n".join(found) if found else "OK")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
