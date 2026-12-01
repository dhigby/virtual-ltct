#!/usr/bin/env python3
"""Validate a course package's completeness and format.

A course "opts in" to the pipeline by having a `00-design.md`. Legacy courses (garbled
Notion imports, stubs) have none, so they are ignored entirely — this check never breaks CI
for them. See process/PROCESS.md for the pipeline this enforces.

Two severities:
  ERROR (exit 1) — a hard format violation in an opted-in course:
    * a lesson file or scenario bank missing `**Estimated time:** N minutes`, or N > 90
    * a lesson file missing one of the four Learning That Lasts phase headings
      (## Connect, ## Content, ## Challenge, ## Change), or having them out of order
    * a quiz file present but missing a pass threshold, a pipe-separated answer key,
      or a canonical '## Answer key' marker above it
    * a malformed `**Design status**` line in 00-design.md
    * a screenshot that is remote, misplaced, missing, unlinkable or undescribed, or an
      image link that cannot be parsed (see check_images)
    * an asset whose name carries an unrecognised delivery suffix (see check_asset_names)

  Retro-fit / backfilled courses (a `00-design.md` whose design status is a retro-fit note)
  are faithful imports of already-delivered content and are grandfathered out of the 4Cs
  phase-heading requirement — see process/backfill.md. They are still checked for duration
  headers and quiz format.

  WARNING (exit 0) — package files not yet present. Mid-pipeline courses are legitimately
    incomplete; full-package presence is enforced by humans at internal review, surfaced by
    /next-step. So missing files are reported, not failed.

Usage:
  python scripts/check_course_package.py            # all opted-in courses
  python scripts/check_course_package.py --course <slug>
"""
import re
import sys
import pathlib
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from disclosure import ANY_KEY_MARKER_RE, CANONICAL_KEY_RE  # noqa: E402
from image_reduce import treatment_for  # noqa: E402  (no Pillow needed for this)

REPO = pathlib.Path(__file__).resolve().parent.parent
MODULES = REPO / "modules"

TIME_RE = re.compile(r"^\*\*Estimated time:\*\*\s*(\d+)\s*minutes", re.MULTILINE)
DESIGN_STATUS_RE = re.compile(r"^\|\s*\*\*Design status\*\*\s*\|(.+)\|", re.MULTILINE)
AUTHOR_SME_RE = re.compile(r"^\|\s*\*\*Author is the SME\*\*\s*\|(.+)\|", re.MULTILINE)
ANSWER_KEY_RE = re.compile(r"^\s*1\.\s*\S+(\s*\\?\|\s*\d+\.\s*\S+)+", re.MULTILINE)
THRESHOLD_RE = re.compile(r"\b\d{1,3}\s*%|\bto pass\b", re.IGNORECASE)

# The answer key's MARKER, not its content, comes from scripts/disclosure.py -- the one
# definition shared by this check, the learner-view renderer, its gate, and the Moodle
# publisher. This script is the authoring-time end of it: it is what makes an author fix
# a non-conforming marker here, rather than discovering at pilot time that the quiz was
# withheld from the learner entirely.

MAX_MINUTES = 90

# --- screenshots ------------------------------------------------------------------------
# Screenshots are the one part of a draft an agent cannot produce: someone has to open the
# tool. So the author writes the link and its alt text first, as the capture brief, and a
# human drops the file in. These rules make the handover checkable -- see
# process/stages/03-draft.md.
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
IMAGE_START_RE = re.compile(r"(?<!\\)!\[")
IMAGE_DEST_RE = re.compile(r"\((?P<src>[^)\s]+)\)")
BLANK_LINE_RE = re.compile(r"\n[ \t]*\n")


def strip_code(text):
    """Blank out fenced blocks and inline code -- nothing in them renders as an image.

    Blanked rather than removed, so every line stays where it was and a line number in a
    report is the one the author sees in their editor.
    """
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    return INLINE_CODE_RE.sub(blank, FENCE_RE.sub(blank, text))


def image_links(text):
    """Return ([(alt, src, line)], [line of each `![` that is not a parseable link]).

    Alt text may hold square brackets so long as they balance, nested or not: Paratext
    messages quoted verbatim often do (`Closing quote [ ' U+2019 ] found ...`), and
    Python-Markdown, which renders both the review site and the Moodle pages, accepts
    them. A regex that stopped at the first `]` skipped such links silently (#114), so
    this walks the brackets the way the renderer does, and hands back what it could not
    parse instead of dropping it -- an unbalanced bracket breaks the published page too.
    A link cannot cross a blank line, so the walk stops at one.
    """
    links, unparsed = [], []
    for m in IMAGE_START_RE.finditer(text):
        i, depth = m.end(), 1
        while i < len(text) and depth:
            if text[i] == "\\":
                i += 2
                continue
            if BLANK_LINE_RE.match(text, i):
                break
            depth += {"[": 1, "]": -1}.get(text[i], 0)
            i += 1
        dest = IMAGE_DEST_RE.match(text, i) if depth == 0 else None
        line = text.count("\n", 0, m.start()) + 1
        if dest:
            links.append((text[m.end():i - 1], dest.group("src"), line))
        else:
            unparsed.append(line)
    return links, unparsed
# Alt text that describes nothing. The point of alt text here is double: it is what a
# screen reader reads out, AND it is the brief telling the human which state to capture.
# "alt text" satisfies neither, and it is what an editor inserts by default.
PLACEHOLDER_ALT = {"alt text", "alt-text", "alt", "image", "img", "picture",
                   "screenshot", "figure", "fig", "todo", "tbd", "x"}


def check_images(folder, slug):
    """Return (errors, warnings) for one course's screenshots.

    ERROR covers the things an author controls while writing: the image is committed
    rather than hotlinked, lives in `assets/`, needs no URL-escaping, and carries real
    alt text.

    A link whose file is not there yet is a WARNING, not an error. That is the normal
    mid-draft state and the whole point of the convention: the agent writes the link and
    its alt text as the capture brief, and the warning list IS the author's shot list
    until a human has opened the tool. Consistent with the completeness warnings below.
    """
    errors, warnings = [], []
    assets = folder / "assets"

    # An image loose in the course folder -- the "dragged a PNG in" case. Caught even if
    # nothing links to it, because the next author will link to it where it lies.
    for p in sorted(folder.iterdir()):
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
            errors.append(f"{slug}/{p.name}: image files live in {slug}/assets/ -- "
                          f"move it there and update the links that point at it")

    linked = set()
    for md in sorted(folder.glob("*.md")):
        links, unparsed = image_links(strip_code(md.read_text(encoding="utf-8")))
        # Fail closed: an image the check cannot read is one none of the rules below
        # reach -- not its file, its alt text, nor the unreferenced-asset sweep.
        for line in unparsed:
            errors.append(f"{slug}/{md.name}:{line}: image link could not be parsed. "
                          f"Write it as ![alt text](assets/<file>), with no title, "
                          f"and keep any square brackets in the alt text balanced.")
        for alt, src, _ in links:
            alt = alt.strip()
            linked.add(urllib.parse.unquote(src))
            where = f"{slug}/{md.name}: image {src!r}"

            if src.lower().startswith(("http://", "https://")):
                errors.append(f"{where} is hotlinked. Commit the file under "
                              f"{slug}/assets/ instead -- a remote image rots, and takes "
                              f"the published page's picture with it.")
                continue
            if not src.startswith("assets/"):
                errors.append(f"{where} must be under assets/ (e.g. "
                              f"assets/ss-01-<what-it-shows>.png)")
                continue

            name = urllib.parse.unquote(src)
            if name != src:
                errors.append(f"{where} needs URL-escaping -- rename the file to use "
                              f"lowercase, digits and hyphens only")
            if not (folder / name).exists():
                warnings.append(f"{slug}/{md.name}: screenshot not captured yet -- "
                                f"{name} ({alt[:60]}{'...' if len(alt) > 60 else ''})")
            if alt.lower().strip(" .:-") in PLACEHOLDER_ALT or not alt:
                errors.append(f"{where} has placeholder alt text {alt!r}. Describe the "
                              f"exact state shown -- it is both the screen-reader text "
                              f"and the brief for whoever captures the shot.")

    if assets.is_dir():
        for p in sorted(assets.iterdir()):
            if p.is_file() and f"assets/{p.name}" not in linked:
                errors.append(f"{slug}/assets/{p.name} is not referenced by any lesson -- "
                              f"link it or delete it")

    return errors, warnings

def check_asset_names(folder, slug):
    """Return errors for asset names whose delivery suffix the publisher won't recognise.

    An author asks for a screenshot to be sent unreduced by naming it `<stem>.full.png`,
    or reduced further with `<stem>.small.png` (scripts/image_reduce.py). A typo there
    must fail here: the publisher would quietly give `x.ful.png` the standard reduction,
    and the dense dialog the author meant to protect would ship blurred.
    """
    errors = []
    assets = folder / "assets"
    if not assets.is_dir():
        return errors
    for p in sorted(assets.iterdir()):
        if p.is_file() and treatment_for(p.name) is None:
            stem = p.name.split(".", 1)[0]
            errors.append(f"{slug}/assets/{p.name}: unrecognised delivery suffix -- use "
                          f"{stem}.full{p.suffix} (send the original) or "
                          f"{stem}.small{p.suffix} (smaller), or no suffix")
    return errors


# The Learning That Lasts four-phase lesson structure, as H2s in this order.
PHASES = ("Connect", "Content", "Challenge", "Change")
PHASE_RES = {p: re.compile(rf"^##\s+{p}\b", re.MULTILINE) for p in PHASES}


def is_lesson(name):
    # 01-*.md, 02-*.md, ... but not the package's own non-lesson files
    if not re.match(r"^\d{2}-", name):
        return False
    if re.fullmatch(r"\d{2}-design\.md", name):
        return False
    return not name.endswith(("-scenario-bank.md", "-mentor-guide.md",
                              "-quiz.md", "-video-script.md"))


# --- every lesson carries a visual --------------------------------------------------------
# A course teaches a tool, and a lesson that is a wall of prose asks the learner to picture
# software they have never seen. So every lesson carries one visual -- a screenshot, a
# diagram, an image, or a video. Two forms count, and both can be written before the
# artifact itself exists, which is what lets an agent finish a draft:
#
#   ![<what it shows>](assets/...)   an image -- check_images above owns its rules, and the
#                                    file may legitimately not be captured yet (stage 3e)
#   **Watch the video:** ...         a video -- the convention already documented in
#                                    .claude/skills/training-content/references/
#                                    markdown-styling.md, and recorded at stage 8
#
# The overview video belongs to the course, not to a lesson: a `**Watch the video:**` line
# in README.md above its first `##`, the part the publisher sends to Moodle as the course
# description, so someone sees it before they start (Doug, 2026-10-26). It is reported
# separately because the fix is a different artifact. Courses drafted before then carry
# it in lesson 1 instead, and that still counts -- as the overview and as lesson 1's
# visual -- so no course already in flight has to change.
#
# WARNING, not error, for the same reason a missing screenshot file is: a half-drafted
# lesson legitimately has no visual yet, and failing CI on the normal mid-draft state would
# break the very workflow this supports. The gate is stage 3e (scripts/course_stage.py),
# and the alignment reviewer blocks on it at stage 4.
WATCH_RE = re.compile(r"^\*\*Watch the video:\*\*", re.MULTILINE)


def readme_intro(text):
    """The part of a README above its first `##` -- what Moodle shows as the description."""
    return text.split("\n## ", 1)[0]


def lesson_visuals(folder):
    """Return (lessons_missing_a_visual, overview_video_missing).

    Both are lists of file names, in lesson order. Structured rather than prose so that
    course_stage.py can report the shortfall without parsing warning strings. The second
    holds README.md when neither the README nor lesson 1 carries the overview video.
    """
    readme = folder / "README.md"
    in_readme = readme.exists() and WATCH_RE.search(
        readme_intro(strip_code(readme.read_text(encoding="utf-8")))) is not None
    lessons = sorted((p for p in folder.glob("*.md") if is_lesson(p.name)),
                     key=lambda p: p.name)
    missing, in_lesson_1 = [], False
    for i, p in enumerate(lessons):
        text = strip_code(p.read_text(encoding="utf-8"))
        has_image = bool(image_links(text)[0])
        has_video = WATCH_RE.search(text) is not None
        if i == 0 and has_video:
            in_lesson_1 = True
        if not (has_image or has_video):
            missing.append(p.name)
    overview = [] if (in_readme or in_lesson_1 or not lessons) else ["README.md"]
    if overview and missing[:1] == [lessons[0].name]:
        # One fix at a time, as before the video moved: placing it in lesson 1 clears both.
        missing = missing[1:]
    return missing, overview


def check_visuals(folder, slug):
    """Return (errors, warnings) for the every-lesson-has-a-visual rule. Warnings only."""
    missing, overview = lesson_visuals(folder)
    warnings = []
    for name in overview:
        warnings.append(f"{slug}/{name}: the course needs its overview video -- a "
                        f"'**Watch the video:** ...' line above the first '##' heading, "
                        f"scripted at stage 3d")
    for name in missing:
        warnings.append(f"{slug}/{name}: no visual yet -- every lesson needs a screenshot, "
                        f"diagram, image or video (see process/stages/03-draft.md)")
    return [], warnings


def check_course(folder):
    """Return (errors, warnings) for one opted-in course folder."""
    errors, warnings = [], []
    slug = folder.name
    files = {p.name: p for p in folder.glob("*.md")}

    # --- 00-design.md status line ---
    retrofit = False
    design = files.get("00-design.md")
    if design:
        text = design.read_text(encoding="utf-8")
        m = DESIGN_STATUS_RE.search(text)
        if not m:
            errors.append(f"{slug}/00-design.md: no '**Design status**' line found")
        else:
            status = m.group(1).strip()
            # A retro-fit course records its faithful-import provenance in the status line
            # (e.g. "Draft (retro-fit from delivered content — pending approval)"). Such
            # courses are grandfathered out of the 4Cs phase-heading check below.
            retrofit = "retro-fit" in status.lower() or "retrofit" in status.lower()
            # Accept: "Draft", "Draft (<note>)", or "Approved by <name> on <YYYY-MM-DD>".
            if not re.fullmatch(r"Draft(\s*\(.+\))?", status) and not re.fullmatch(
                    r"Approved by .+ on \d{4}-\d{2}-\d{2}", status):
                errors.append(f"{slug}/00-design.md: malformed design status '{status}' "
                              f"(expected 'Draft', 'Draft (<note>)', or "
                              f"'Approved by <name> on <YYYY-MM-DD>')")
        # Stage 6 is an agent review, which cannot check that a course is true; so a course
        # whose Author is not the SME needs a named third person at stage 5. Asked while the
        # design is a draft, which is when the Design Approver can still act on it; designs
        # approved before 2026-12-01 don't have the row and are not nagged about it.
        sme = AUTHOR_SME_RE.search(text)
        answer = sme.group(1).strip() if sme else ""
        draft = bool(m) and m.group(1).strip().startswith("Draft")
        if draft and not retrofit and not re.match(
                r"(Yes\b|No\b.*SME:\s*(?!to be found)\S)", answer, re.I):
            warnings.append(f"{slug}/00-design.md: the '**Author is the SME**' row is "
                            f"missing or unanswered -- 'Yes', or 'No -- SME: <name>' "
                            f"(see process/stages/05-sme-factcheck.md)")

    # --- lessons + scenario bank: duration header ---
    timed = [p for name, p in files.items()
             if is_lesson(name) or name.endswith("-scenario-bank.md")]
    for p in sorted(timed):
        m = TIME_RE.search(p.read_text(encoding="utf-8"))
        if not m:
            errors.append(f"{slug}/{p.name}: missing '**Estimated time:** N minutes' header")
        elif int(m.group(1)) > MAX_MINUTES:
            errors.append(f"{slug}/{p.name}: {m.group(1)} minutes exceeds the {MAX_MINUTES}-minute cap")

    # --- lessons: Learning That Lasts phase headings, in order ---
    # Retro-fit / backfilled courses are faithful imports of delivered content and are
    # grandfathered out of the 4Cs structure (see process/backfill.md).
    for p in [] if retrofit else sorted(pp for name, pp in files.items() if is_lesson(name)):
        text = p.read_text(encoding="utf-8")
        positions = {}
        for phase in PHASES:
            m = PHASE_RES[phase].search(text)
            if m:
                positions[phase] = m.start()
        missing = [phase for phase in PHASES if phase not in positions]
        if missing:
            errors.append(f"{slug}/{p.name}: missing phase heading(s): "
                          + ", ".join(f"## {phase}" for phase in missing))
        elif list(positions) != sorted(positions, key=positions.get):
            found_order = sorted(positions, key=positions.get)
            errors.append(f"{slug}/{p.name}: phase headings out of order "
                          f"(found {' -> '.join(found_order)})")

    # --- quiz format (only if a quiz exists) ---
    quiz = next((p for name, p in files.items() if name.endswith("-quiz.md")), None)
    if quiz:
        qtext = quiz.read_text(encoding="utf-8")
        if not THRESHOLD_RE.search(qtext):
            errors.append(f"{slug}/{quiz.name}: no pass threshold stated in the body")
        if not ANSWER_KEY_RE.search(qtext):
            errors.append(f"{slug}/{quiz.name}: no pipe-separated answer key found")
        markers = ANY_KEY_MARKER_RE.findall(qtext)
        if not markers:
            errors.append(f"{slug}/{quiz.name}: the answer key is not marked -- put it "
                          f"under a '## Answer key' heading")
        for marker in markers:
            if not CANONICAL_KEY_RE.match(marker.strip()):
                errors.append(
                    f"{slug}/{quiz.name}: answer key marked {marker.strip()!r} -- it must "
                    f"be a '## Answer key' heading (optionally qualified, e.g. "
                    f"'## Answer key (Section 1)'). The learner view is built by stripping "
                    f"these blocks, so an unrecognised marker withholds the whole quiz.")

    # --- screenshots ---
    img_errors, img_warnings = check_images(folder, slug)
    errors += img_errors
    warnings += img_warnings
    errors += check_asset_names(folder, slug)

    # --- every lesson carries a visual ---
    vis_errors, vis_warnings = check_visuals(folder, slug)
    errors += vis_errors
    warnings += vis_warnings

    # --- completeness (warnings only) ---
    if not any(is_lesson(n) for n in files):
        warnings.append(f"{slug}: no numbered lesson files yet")
    for suffix, label in (("-scenario-bank.md", "scenario bank"),
                          ("-mentor-guide.md", "mentor guide"),
                          ("-quiz.md", "quiz"),
                          ("-video-script.md", "video script")):
        if not any(n.endswith(suffix) for n in files):
            warnings.append(f"{slug}: no {label} yet")

    return errors, warnings


def main():
    only = None
    if len(sys.argv) == 3 and sys.argv[1] == "--course":
        only = sys.argv[2]

    folders = []
    for f in sorted(MODULES.glob("*/")):
        if f.name == "_template":
            continue
        if not (f / "00-design.md").exists():
            continue  # not opted into the pipeline
        if only and f.name != only:
            continue
        folders.append(f)

    if only and not folders:
        target = MODULES / only
        if not target.exists():
            sys.exit(f"No such course: modules/{only}")
        print(f"modules/{only} has no 00-design.md — not opted into the pipeline; nothing to check.")
        return

    # The design gate (spec 012, FR-001). Checked across every course, opted in or not:
    # an assignment file is a new kind of package file with mentor-only content, and
    # nothing yet knows how to keep that content from a learner.
    all_errors = [f"{p.relative_to(MODULES).as_posix()}: assignments wait on the spec 012 "
                  f"design approval -- remove this file until it is recorded"
                  for p in sorted(MODULES.rglob("*-assignment.md"))]
    all_warnings = []
    for f in folders:
        e, w = check_course(f)
        all_errors += e
        all_warnings += w

    for w in all_warnings:
        print("WARNING:", w)
    for e in all_errors:
        print("ERROR:", e)

    print(f"\nChecked {len(folders)} opted-in course(s): "
          f"{len(all_errors)} error(s), {len(all_warnings)} warning(s).")
    if all_errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
