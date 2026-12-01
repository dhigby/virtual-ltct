"""scripts/review_undo.py: the Author's `undo N` reply to the agent internal review.
Run: python -m pytest tests/

The git tests build a throwaway repo in a temp dir; this repo is never touched.
"""
import os, pathlib, subprocess, sys
import pytest
REPO = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "review_undo.py"
sys.path.insert(0, str(REPO / "scripts"))
import review_undo as ru


@pytest.mark.parametrize("comment,want", [
    ("undo 3", [3]),
    ("Undo 2, 5", [2, 5]),
    ("undo #2 and #5", [2, 5]),
    ("undo 4 4", [4]),
    ("undo 1\nbecause the original wording was clearer than 12 others", [1]),
    ("please undo 3", []),
    ("looks good", []),
    ("undone", []),
])
def test_requested(comment, want):
    assert ru.requested(comment) == want


def git(cwd, *args):
    return subprocess.run(("git",) + args, cwd=cwd, check=True, capture_output=True,
                          text=True).stdout


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q", "-b", "course/x")
    git(tmp_path, "config", "user.email", "t@example.org")
    git(tmp_path, "config", "user.name", "t")
    f = tmp_path / "lesson.md"
    f.write_text("a\nb\nc\n", encoding="utf-8")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-qm", "draft")
    for n, (old, new) in enumerate([("a", "A"), ("c", "C")], start=1):
        f.write_text(f.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
        git(tmp_path, "commit", "-qam", "Internal review #%d: lesson.md — %s" % (n, new))
    return tmp_path


def run(cwd, comment):
    return subprocess.run((sys.executable, str(SCRIPT), comment), cwd=cwd,
                          capture_output=True, text=True)


def test_undo_reverts_exactly_the_named_action(repo):
    r = run(repo, "undo 1")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "#1 undone" in r.stdout
    assert (repo / "lesson.md").read_text(encoding="utf-8") == "a\nb\nC\n"


def test_undo_twice_says_already_undone(repo):
    run(repo, "undo 2")
    r = run(repo, "undo 2")
    assert r.returncode == 0
    assert "already undone" in r.stdout


def test_unknown_number_fails_and_says_so(repo):
    r = run(repo, "undo 1, 9")
    assert r.returncode == 1
    assert "#1 undone" in r.stdout and "#9" in r.stdout
    assert (repo / "lesson.md").read_text(encoding="utf-8") == "a\nb\nC\n"


def test_conflicting_revert_is_skipped_not_forced(repo):
    f = repo / "lesson.md"
    f.write_text("AA\nb\nC\n", encoding="utf-8")
    git(repo, "commit", "-qam", "Internal review #3: lesson.md — AA")
    r = run(repo, "undo 1")
    assert r.returncode == 1
    assert "could **not** be undone" in r.stdout
    assert f.read_text(encoding="utf-8") == "AA\nb\nC\n"
    assert git(repo, "status", "--porcelain") == ""
