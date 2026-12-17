# Contributing

The team builds courses with **Claude Code** in this repo. The full method — the 8-stage
pipeline, the per-stage agents, and the roles — lives in
[`process/PROCESS.md`](process/PROCESS.md). New to the team? Start with
[`ONBOARDING.md`](ONBOARDING.md).

## The one thing to remember

Open the repo in Claude Code and run:

```
/work-on <course-slug>
```

That's how every session starts. It pins the session to **one** course, puts you on that
course's branch, and tells you the single next thing to do — no git knowledge needed. Run
`/next-step` (read-only) to check where a course stands without starting on it, or bare to
list the courses in the pipeline and pick one.

## How a course gets built (the short version)

A **course** is one folder under `modules/<slug>/`; a **lesson** is one numbered file
inside it (`01-*.md`, …), capped at 90 minutes. Every course moves through eight stages —
each with a one-page how-to under [`process/stages/`](process/stages/):

**Design → approve → draft → alignment check → SME fact-check → internal review → pilot →
record & publish to Moodle.**

Each course has one **Course production tracker** issue (open one from the
[issue template](.github/ISSUE_TEMPLATE/course-production.yml)); its checkboxes are the
per-course to-do list. Don't start drafting before the design is approved.

## Adding a brand-new course

1. Copy [`modules/_template/`](modules/_template/) to `modules/<your-slug>/` and fill in
   the `README.md` frontmatter (title, slug, competencies, outcome level).
2. Open a **Course production tracker** issue (Issues → New issue → *Course production
   tracker*). A maintainer adds it to the board at status `Design`.
3. Run `/work-on <slug>` and follow it from stage 1. It creates the course's branch
   (`course/<slug>`) for you.

To propose an idea without starting production yet, use the **Propose a course** issue
template instead.

## The course package

Every content course ends up with this set of files — copy them from
[`modules/_template/`](modules/_template/):

| File | Purpose |
| --- | --- |
| `00-design.md` | Course design doc — objectives, module breakdown, assessment plan. **Approved before content drafting.** |
| `README.md` | Frontmatter + learner-facing intro and table of contents. |
| `01-*.md`, `02-*.md`, … | Numbered lesson content (each ≤ 90 minutes, opening with `**Estimated time:** X minutes`). |
| `NN-scenario-bank.md` | Applied practice scenarios, foundational → complex. |
| `NN-mentor-guide.md` | Facilitator notes and answer guidance for the scenario bank. |
| `NN-quiz.md` | Assessment questions with a pass threshold and answer key in the body. |
| `NN-video-script.md` | Script for the video-recording step at stage 8. |

Sub-files don't carry their own frontmatter — only `README.md` does. See
`modules/_template/README.md` for the full explanation and a frontmatter example.

## Editing the frontmatter (the part between the `---` lines)

Most of the time you only edit content below the frontmatter. If you change which
competencies a course teaches, edit the `competencies:` list — each name **must match
exactly** one in [`competencies.yaml`](competencies.yaml), or it won't count toward
coverage (and CI fails). Don't edit `status`/`priority` here — those live on the Project
board.

## Visuals: every lesson has one

Teaching a tool means showing it. So **every lesson has at least one visual** — a
screenshot, a diagram, an image, or a video. A lesson that is all prose asks the reader to
picture a screen they have never seen.

Which one depends on what the learner needs:

| Use a… | When |
| --- | --- |
| **Screenshot** | They have to find or recognise something on screen. The usual choice. |
| **Diagram** | You're showing how parts relate, or a decision: "if this, then that." |
| **Image** | A photo of real hardware or a field setup makes the point. |
| **Video** | You're orienting them to a whole workflow before they try it. |

**The overview video goes on the course's front page, not in lesson 1.** Put it in the
course's `README.md`, just under the title and above the first `##` heading, so it
appears on the course description in Moodle. Lesson 1 needs its own visual like any
other lesson. (A course drafted before 26 October 2026 may keep it in lesson 1.) While
the video is still unrecorded, the README carries this line, and whoever publishes
the course replaces it with the real link:

```markdown
**Watch the video:** _To be recorded at stage 8._
```

Don't commit the video file itself — videos live on Vimeo or Drive and are linked.

`/next-step` tells you which lessons still need a visual, and the alignment check (stage 4)
won't pass a course that has a lesson without one.

### Screenshots and diagrams

These are committed files. They go in the course's own `assets/`
folder, named so the filename says what the picture is:

```text
modules/<course-slug>/assets/ss-01-run-basic-checks.png
```

`ss`, then the lesson number, then what it shows — lowercase, hyphens, no spaces. Link to
it from the lesson with a **description of what the picture shows**, not the word "image":

```markdown
![The Run basic checks dialog with Quotations ticked and all NT books selected.](assets/ss-01-run-basic-checks.png)
```

That description does three jobs: it's what someone using a screen reader hears, it tells
a reviewer whether the right thing was captured, and — if the picture hasn't been taken
yet — it tells whoever takes it which state to put the tool in. So Claude will often write
the link *before* the picture exists; `/next-step` then lists the shots still needed. CI
rejects `![alt text](…)`.

Two things to watch: **paste the file into the repo**, never link to an image on Google
Drive, Notion or a website (those links expire and the picture silently disappears from
the published course); and **remember the repo is public**, so check the shot for
unpublished translation text, personal details or anything else that shouldn't be seen.

A diagram works the same way — save it as an `.svg` in `assets/`, with the same naming and
the same description. (Don't write a ` ```mermaid ` block: nothing in this repo draws
those, so it would appear on the published page as a lump of code.)

## Adding or fixing a library resource

The [resource library](https://competencies.languagetechnology.org/library/) lists guides,
how-tos, tool documentation and other reference material outside any course. Every entry
lives in one file, [`resources.yaml`](resources.yaml), and the library page and each
competency's *Further Information* list are built from it.

To add one, open the repo in Claude Code and say something like:

```
Add a library resource: "Installing Keyman on Android", https://help.keyman.com/...,
one line saying what it covers, for the Keyboards competency.
```

Give it the **title**, the **link**, a **one-line description** and the **competencies** it
supports. Claude Code fills in the type and language, checks the competency names against
the framework, and opens the change for review. You don't need to know git. The resource
appears on the site a few minutes after the change merges. To fix a broken link or a wrong
description, say which resource and what's wrong in the same way.

A few rules:

- Link to where the material lives. Don't put a video or a big PDF into the repo.
- Only public material. Anything partner-only can't go on the public site.
- If a description would say something about a particular language's script or
  spelling, write it yourself or ask the person who knows. Don't let Claude Code guess.

A weekly check opens a **Broken resource links** issue when a link stops working.

## What not to commit

- Large video files. Link to Vimeo or Google Drive instead (put the URL under
  `external_links:` in the frontmatter). Screenshots and small images are fine — see above.
- `COVERAGE.md` — it's generated automatically; don't hand-edit it.

## Backfilling legacy courses

Many older courses were delivered from Cypher for Business and imported here only as stubs
or rough README files. Making this repo their true source of truth is the
[backfill workstream](process/backfill.md), tracked in [`BACKFILL.md`](BACKFILL.md).

## Reviewing a course without reading markdown

Every course in the pipeline is published as an ordinary website, so a reviewer or a pilot
learner never has to open a `.md` file or read a diff:

| You are… | Open |
|---|---|
| an **SME** (stage 5) or **internal reviewer** (stage 6) | `https://competencies.languagetechnology.org/review/<course-slug>/` |
| giving it to a **pilot learner** (stage 7) | `https://competencies.languagetechnology.org/learn/<course-slug>/` |

The `/learn/` version leaves out the design document, the mentor guide and the quiz answer
key — so **send a pilot learner that one**, not `/review/`.

You don't need to install anything to read either. They rebuild a couple of minutes after
each push, from the course's own branch until it merges and from `main` afterwards, so the
link keeps working all the way through. Leave feedback as PR or tracker-issue comments, as
before. `/next-step <slug>` prints the right link from stage 4 on, and `/review-site <slug>`
serves it on your own machine if you're editing.

**These links are unlisted, not private.** They aren't indexed by search engines and
nothing links to them from the public competency site, but this repo is public, so anyone
you give the link to can open it — no sign-in. That's fine for a draft course; just don't
treat the URL as a password.

> Don't run `mkdocs gh-deploy` yourself — it republishes the whole site and would wipe
> every course preview until the next automatic build.

## Getting a pull request merged

A pull request needs **one approval**, from anyone with write access except you. Pick a
teammate who knows the subject and request their review on GitHub, or ask Claude to. Once
they approve, **you merge it**. You don't need to wait for the maintainer. Details, and who
installs plugin updates:
[who can approve, merge and install](process/PROCESS.md#who-can-approve-merge-and-install).

## Small fixes without Claude Code (appendix)

For a typo or a one-line change you don't need Claude Code:

- **Browser:** open the file on github.com, click the pencil (✏️), edit below the
  frontmatter, and choose "Create a new branch and start a pull request."
- **GitHub Desktop:** clone `dhigby/virtual-ltct`, edit in any text editor, commit, push.

Full course authoring, though, runs through the pipeline above.

## Questions

Open an issue, or ask in the team channel.
