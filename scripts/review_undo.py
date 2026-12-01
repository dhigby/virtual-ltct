#!/usr/bin/env python3
"""Undo numbered internal-review actions on the current branch, without the Author
touching git.

The internal-review agent (stage 6, .claude/agents/internal-reviewer.md) commits each
action it takes as `Internal review #N: ...`, and its report on the pull request numbers
them the same way. The Author answers with a comment such as `undo 3` or `undo 2, 5`;
.github/workflows/internal-review-undo.yml runs this script, which reverts exactly those
commits, newest first, and prints a plain-words result for the workflow to post back.

A revert that conflicts (a later action changed the same lines) is skipped and reported,
never forced: the Author can undo the later action first, or ask for help.

Usage:
  python scripts/review_undo.py "undo 2, 5"     # revert, print the result
  python scripts/review_undo.py --dry-run "undo 2"
Exit 0 when every requested action was undone, 1 otherwise.
"""
import argparse
import re
import subprocess
import sys

UNDO_RE = re.compile(r"^\s*undo\b(.*)", re.I | re.S)
SUBJECT_RE = re.compile(r"^Internal review #(\d+):")


def requested(comment):
    """The action numbers an `undo` comment asks for, in order, without repeats.

    Only the first line counts, so a comment can explain itself underneath. Anything
    that does not start with "undo" asks for nothing.
    """
    m = UNDO_RE.match(comment or "")
    if not m:
        return []
    first = m.group(1).split("\n", 1)[0]
    out = []
    for n in re.findall(r"#?(\d+)", first):
        if int(n) not in out:
            out.append(int(n))
    return out


def git(*args, check=True):
    return subprocess.run(("git",) + args, capture_output=True, text=True, check=check)


def actions_on_branch():
    """{action number: commit sha} for every `Internal review #N:` commit, newest wins."""
    log = git("log", "--format=%H %s").stdout
    found = {}
    for line in log.splitlines():
        sha, _, subject = line.partition(" ")
        m = SUBJECT_RE.match(subject)
        if m and int(m.group(1)) not in found:
            found[int(m.group(1))] = sha
    return found


def already_undone():
    """Action numbers whose revert is already on the branch."""
    log = git("log", "--format=%s").stdout
    return {int(n) for n in re.findall(r'^Revert "Internal review #(\d+):', log, re.M)}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("comment")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    wanted = requested(args.comment)
    if not wanted:
        print("I couldn't find any action numbers in that comment. Write, for example, "
              "`undo 3` or `undo 2, 5`.")
        return 1

    actions, undone = actions_on_branch(), already_undone()
    lines, ok = [], True
    # Newest first: a later action is the likeliest to have touched the same lines.
    order = sorted(wanted, key=lambda n: -n)
    for n in order:
        if n in undone:
            lines.append("- #%d was already undone." % n)
            continue
        sha = actions.get(n)
        if not sha:
            lines.append("- #%d: there is no internal-review action with that number." % n)
            ok = False
            continue
        if args.dry_run:
            lines.append("- #%d would be undone (%s)." % (n, sha[:7]))
            continue
        r = git("revert", "--no-edit", sha, check=False)
        if r.returncode == 0:
            lines.append("- #%d undone." % n)
        else:
            git("revert", "--abort", check=False)
            lines.append("- #%d could **not** be undone automatically: a later change "
                         "touched the same lines. Undo that later action first, or ask "
                         "the maintainer." % n)
            ok = False
    print("\n".join(sorted(lines, key=lambda l: int(re.search(r"#(\d+)", l).group(1)))))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
