---
description: Publish one course to Moodle, for a pilot learner or for delivery
argument-hint: [course-slug]
allowed-tools: Read, Glob, Grep, Bash(python scripts/course_stage.py:*), Bash(python scripts/publish_moodle.py:*), Bash(python scripts/moodle_client.py:*), Bash(python scripts/check_moodle_payload.py:*), Bash(git rev-parse:*), Bash(git status:*)
---

You publish one LTC course into Moodle, where learners actually take it. Moodle is the
delivery platform (see [`INTENT.md`](../../INTENT.md)); this repo stays the source of
truth, and the publish is always one-way, repo → Moodle.

Requested course: `$ARGUMENTS`

## 1. Work out which course

- **A slug was given:** use it.
- **No slug, and this session is on a `course/<slug>` branch:** that's the course. Get it
  with `git rev-parse --abbrev-ref HEAD` then
  `python scripts/course_stage.py --resolve <branch>`.
- **No slug and not on a course branch:** run `python scripts/course_stage.py --all`,
  show the table, and stop. Don't guess.

## 2. Check the stage before pushing anything

```bash
python scripts/course_stage.py --slug <slug>
```

That script is the single source of stage detection — don't re-derive it by hand.
Publishing belongs at **stage 7** (pilot) or **stage 8** (publish). If the course is
earlier than that, say so and stop: the stages are gates, and a course that has not been
fact-checked or reviewed should not be in front of a learner.

Stages 4-7 leave no trace in the repo, so the script reports a course in any of them as
**`4-7`**, with stage number 4. Don't treat that 4 as "too early". When the stage label is
`4-7`, ask the user whether the course's tracker issue is at **Pilot** (its stage 6 box
ticked and its PR merged). Go on only on a yes. If not, or if the PR is still open, stop.

## 3. Check the connection

```bash
python scripts/moodle_client.py --whoami
```

It prints the site, the account, and whether the token can call each function the publish
needs. If anything is missing, the fix is in
[`moodle/local_ltuse/README.md`](../../moodle/local_ltuse/README.md) — don't work around it.

`MOODLE_URL` and `MOODLE_TOKEN` come from the environment. The repo is public, so they are
never written to a file here. In PowerShell:

```powershell
$env:MOODLE_URL = 'https://moodle.example.org'
$env:MOODLE_TOKEN = '<token>'
```

## 4. Dry run first, always

```bash
python scripts/publish_moodle.py --slug <slug> --dry-run
```

This builds the payload, runs the disclosure gate over it, and prints every call it would
make without sending any. Show the output. If the gate fails, **stop** — nothing may be
published, and the message names the file and the leaked text.

Two refusals are normal and are not bugs to route around:

- *"NOT PUBLISHABLE: no lesson files"* — a backfill placeholder whose content is still
  only its README. It needs [`BACKFILL.md`](../../BACKFILL.md) first.
- *"WITHHELD"* — a quiz whose answer key could not be cleanly separated. Fix the
  `## Answer key` marker rather than passing `--allow-withheld`.

## 5. Publish

```bash
python scripts/publish_moodle.py --slug <slug>
```

There is no category to choose: the publish works it out from the stage. Before the
`moodle:` link is in the README it is a pilot, and the course goes to **LTC Pilots**; once
the link is there it is the delivery, and the publish moves the course to **LTC
Published**, where organisations can be enrolled. A course listed in
`moodle/site/org-courses.yaml` goes to its organisation's category either way. The publish
prints the outcome as `placement moved to …` or `placement … (already there)`.

The publish is **idempotent** — every module is addressed by an idnumber derived from its
source file's number, so running it again updates rather than duplicates. Re-running after a
content fix is the normal way to work, not something to avoid.

A module the repo no longer has (a lesson renamed, renumbered or removed) is **retired** at
the end of the publish: hidden and moved into a hidden "Retired" section, never deleted,
and listed under `retire`. Report those lines to the user: one they didn't expect usually
means a file was renamed by accident.

The course is created **hidden**. At stage 7, the author makes it visible on the course's
Pilot learners page once their trial student is enrolled. At stage 8, a site admin does.

**Lesson pages are "Mark as done" (issue #147).** A course published before 2026-12-17 still
has its lesson pages set to complete when opened, and the publish reports each one as
`completion ... differs` and exits 1. Switching them **resets every learner's completion of
the course**, so never do it on your own initiative. Ask the user whether the course's
learners have been told. Only once they confirm, publish again with `--reset-completion`, and
report the `completion  RESET on N module(s)` line. The same first publish also merges the
course's old one-section-per-lesson layout into one section (`sections  N old section(s)
merged`); nothing is lost, and nothing needs doing about it. If it reports old sections
**left** on the course page, their description holds someone's own text: tell the user, who
moves the text or deletes the section in Moodle.

## 6. Output

```
📦 <slug> — published to Moodle

✅ <n> lesson page(s), <n> asset(s), <n> quiz question(s)
🔗 Course:  <the course URL the script printed>
📍 Stage:   <stage name>

▶ Next:  <the one thing to do next>

⚠ <only if: something was withheld, a video is still unrecorded, or the course is hidden>
```

At **stage 7**, the next steps are the author's, in this order
([`process/stages/07-pilot.md`](../../process/stages/07-pilot.md) steps 3-6):

1. Open the course and look at it, using **Switch role to… → Student** for the learner's
   view. This needs the **LTC course author** role on LTC Pilots; if they can't see the
   course, a site admin gives them that role
   ([`moodle/site/README.md`](../../moodle/site/README.md#course-authors-and-pilots)).
2. If the trial student has no account, ask the site team to create one.
3. Enrol them on the course's **More → Pilot learners** page, by their exact email address.
4. Show the course with the button on the same page, then send the learner the Moodle
   course URL — never the `/review/<slug>/` URL, which contains the answer key and the
   mentor guide's scoring notes.

At **stage 8**, remind the user to record the published course URL in the module's
`README.md` frontmatter under `external_links: moodle:`. That key is what
`course_stage.py` reads to report the course as Online, so without it the pipeline still
thinks the course is unpublished.

That key is also what turns the course's **completion badge** on and adds its
**certificate** (spec 013): a pilot publish issues neither. So at stage 8 walk the user
through [`process/stages/08-publish.md`](../../process/stages/08-publish.md) steps 5-7 in
order: record the `moodle:` link, suspend the pilot learners' **manual** enrolments, make
the course visible, then run this command again as the delivery and check for the line
`recognition  badge ..., activated; certificate created`.

## Rules

- **Verify, then push.** Never publish a payload that has not passed
  `check_moodle_payload.py`. There is no `--force`, deliberately: once a page is on a
  server learners can reach, a disclosure failure has already happened.
- **One-way.** Never copy content from Moodle back into the repo. Anything edited in
  Moodle is overwritten by the next publish; change the markdown instead.
- **Never send a pilot learner a `/review/` URL.**
- **Don't touch learner data.** Enrolment, grades and attempts are Moodle's; this repo
  holds none of it.
- **Never pass `--reset-completion` without the user's go-ahead** that the course's learners
  have been told: it wipes their recorded progress in that course.
