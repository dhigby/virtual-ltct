"""Lesson names in Moodle carry their number, so "in lesson 3 we learned…" can be found in
the course index. Run: python -m pytest tests/

Builds a throwaway course in a temp dir; the real modules/ tree is never touched.
"""
import pathlib, sys
import pytest
REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import moodle_payload as mp

README = """---
title: Fixture course
slug: fixture-course
competencies:
  - Translation Tools
content_type: content
---

# Fixture course

A fixture.
"""


def lesson(h1):
    return "# %s\n\n**Estimated time:** 30 minutes\n\n## Connect\n\nHello.\n" % h1


@pytest.fixture
def build(tmp_path):
    folder = tmp_path / "modules" / "fixture-course"
    folder.mkdir(parents=True)
    (folder / "README.md").write_text(README, encoding="utf-8")

    def make(files):
        for name, text in files.items():
            (folder / name).write_text(text, encoding="utf-8")
        manifest, _, _ = mp.Payload(folder, "learner").build()
        return {m["source"]: (s, m) for s in manifest["sections"] for m in s["modules"]}
    return make


def test_lessons_are_numbered_on_the_page(build):
    got = build({"01-first.md": lesson("Why Backups Fail"),
                 "02-second.md": lesson("Restoring a Project")})
    for source, want in [("01-first.md", "Lesson 1: Why Backups Fail"),
                         ("02-second.md", "Lesson 2: Restoring a Project")]:
        section, mod = got[source]
        assert mod["name"] == want
        # Issue #147: lessons share one section, so the number is on the page, not a heading.
        assert section["name"] == mp.CONTENT_SECTION_NAME


def test_non_lessons_are_not_numbered(build):
    got = build({"01-first.md": lesson("Why Backups Fail"),
                 "02-scenario-bank.md": lesson("Scenario bank")})
    assert got["02-scenario-bank.md"][1]["name"] == "Scenario bank"


@pytest.mark.parametrize("h1", ["Lesson 1 — What the Check Does", "Lesson 1: Topic",
                                "Module 1: FLEx Fundamentals", "MODULE 1: OS FUNDAMENTALS",
                                "1. Adding Illustrations"])
def test_an_already_numbered_title_is_left_alone(build, h1):
    assert build({"01-first.md": lesson(h1)})["01-first.md"][1]["name"] == h1


def test_a_course_that_numbers_some_lessons_keeps_its_own_scheme(build):
    got = build({"01-first.md": lesson("Module 1: Basics"),
                 "02-second.md": lesson("Reflection and Commitment")})
    assert got["02-second.md"][1]["name"] == "Reflection and Commitment"


def test_a_number_inside_the_title_is_not_a_lesson_number():
    assert mp.lesson_title(lesson("10 Rules for Backups"), "x", 2) == \
        "Lesson 2: 10 Rules for Backups"
    assert mp.lesson_title(lesson("Paratext 9 Settings"), "x", 2) == \
        "Lesson 2: Paratext 9 Settings"
