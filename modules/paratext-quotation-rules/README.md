---
title: Configuring Quotation Rules in Paratext
slug: paratext-quotation-rules
target_outcome_level: "2 - With Assistance"
competencies:
  - Translation Tools
content_type: content
---

# Configuring Quotation Rules in Paratext
### An Interactive Course for Intermediate Users

---

## About This Course

**Audience:** Language Technology Consultants, and others who support translation teams in Paratext, who are comfortable navigating Paratext but have not yet configured quotation checking for a project. You don't need to read the languages of the projects you support: the course teaches you to configure the tool and diagnose what it reports.

**Goal:** By the end of this course you will be able to open a project still at Paratext's default quotation settings, identify the quotation characters a language uses, correct the Quote marks tab to match them, configure the checking rules, run the check, and interpret the results.

**Format:** Each lesson presents a goal, a starting state, a set of discovery prompts (questions to answer before you act), and then the expected configuration you can compare against.

**Estimated time:** Lessons 1–4 run 4¼ hours total (30 + 90 + 60 + 75 minutes); the scenario bank adds 90 minutes. Each individual lesson is capped at 90 minutes — see the duration header at the top of each file.

---

## Course package

This course follows the repo's [content package structure](../../process/PROCESS.md). Work through the numbered files in order:

| File | What it is |
| --- | --- |
| [`01-what-the-quotation-check-does.md`](01-what-the-quotation-check-does.md) | Lesson 1 — why configuration matters (30 min) |
| [`02-setting-up-quote-marks.md`](02-setting-up-quote-marks.md) | Lesson 2 — the Quote marks tab, continuer, apostrophe conflict (90 min) |
| [`03-configuring-quotation-types.md`](03-configuring-quotation-types.md) | Lesson 3 — the Quotation types tab (60 min) |
| [`04-interpreting-and-clearing-the-check.md`](04-interpreting-and-clearing-the-check.md) | Lesson 4 — triage to zero errors (75 min) |
| [`05-scenario-bank.md`](05-scenario-bank.md) | Applied practice: Velna, Menda, Waku (90 min) |
| [`06-mentor-guide.md`](06-mentor-guide.md) | Facilitator notes: project setup, phasing, error seeding |
| [`07-quiz.md`](07-quiz.md) | Assessment quiz |
| [`08-video-script.md`](08-video-script.md) | Recording script for the overview video (delivered on Moodle) |

---

## Prerequisites

Before starting this course confirm you have the following:

**Software**

- Paratext 9.5 installed and licensed on your machine
- A user account with write access to at least one project

**Skills**

- Able to open a project and navigate the Paratext menu bar
- Able to run a basic check (☰ > Tools > Run basic checks...)
- Familiar with the idea that `\p`, `\q`, `\v` etc. are USFM markers (you do not need to know them in depth — the course explains the relevant ones as they appear)

**Practice projects** (see the [mentor guide](06-mentor-guide.md) for setup and distribution)

Your mentor gives you access to each practice project when you need it, and adds you as an
**Administrator** (Lesson 3 and the scenarios change settings only an administrator can change).
Give your mentor the user name your Paratext is registered under (**Help > Registration
information...**). To get a project once you've been given access, use **Paratext > Send/Receive
projects...**, tick the project and click **Send/Receive**.

> **WARNING:** Receive each project once. After that, never Send/Receive it: your changes would
> go to every other learner using that project. Save your work instead. The check runs on your
> own copy, so your work counts without sending it. If Paratext offers to Send/Receive (for
> example, after your mentor changes your permissions), cancel it.

| Before… | Receive |
|---|---|
| Lesson 1 | `TAMBA`: Tamba New Testament, Phase A (used for Lessons 1–3) |
| Lesson 2 | `RUNDA`: Runda New Testament |
| Lesson 4 | `TAMBAB`: the Phase B copy of Tamba, configured and seeded with errors |
| Scenario bank | `VELNA`, `MENDA` and `Waku` |

If you can't use Send/Receive (for example, you have no reliable internet connection), ask your
mentor for a backup file of the project instead, and restore it on your own computer with
**Paratext menu > Advanced > Restore project from file...**. Your mentor gives you each
project's backup only when you reach the lesson that uses it, as in the table above.

---

## The Practice Projects

Every practice project in this course is real Scripture text from a real language, adapted for the course. Each has a course name (Tamba, Runda, Velna, Menda, Waku), and Paratext's project lists show its real language name alongside it. Its quotation marks follow conventions set for this course, so read the tables below as the course's conventions, not as a description of how that language community writes. As in real consulting work, you won't need to read the text itself: the skill is configuring the tool and diagnosing what it reports.

**Starting state.** `TAMBA`, `RUNDA`, `VELNA`, `MENDA` and `Waku` all reach you with Paratext 9.5's default Quotation Rules, which is what every brand-new project gets:

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|----------------------------------|---------|
| First level | `“` | `“` | `”` |
| Second level | `‘` | `‘` | `’` |
| Third level | `“` | `“` | `”` |

**Continuer required at:** `p p/q1 b/q1`. **Quotation types tab:** Use recommended settings, with the Quotation types check off.

These defaults are Paratext's, not any translation team's choice. Part of your job in every exercise is comparing each cell with the conventions below and correcting the ones that differ. `TAMBAB` (Lesson 4) is the exception: it arrives with Tamba's conventions already entered.

Lessons 1–4 use the **Tamba New Testament** project: `TAMBA` for Lessons 1–3, and its Phase B copy `TAMBAB` for Lesson 4. Tamba uses the following quotation conventions:

| Level | Name | Opening mark | Unicode | Closing mark | Unicode |
|-------|------|-------------|---------|-------------|----------|
| First level | Primary speech | `“` | U+201C | `”` | U+201D |
| Second level | Embedded speech | `‘` | U+2018 | `’` | U+2019 |
| Third level | Tertiary (rare) | `“` | U+201C | `”` | U+201D |

**Additional facts about Tamba quotation style:**

- First level (primary speech) uses a Quote Continuer at new paragraph: continued speech repeats the opening mark `“` (U+201C) at the start of each new paragraph, with the closing mark `”` (U+201D) appearing only once, at the very end of the whole speech.
- Second and Third level have no continuer (set to *none*; the defaults fill them, so they must be changed). Nothing is repeated at the head of a new paragraph at those levels, and a Second level quotation can run across paragraph breaks unbroken: in Peter's Psalm 16 citation in Acts 2:25–28, an opening phrase is followed by a `\q1` line that opens both First and Second level (`“ ‘`), and the Second level closes with `’` in 2:28, with no Second level mark repeated at the breaks between.
- Third level is used only in Matthew, John, and Revelation where a character quotes scripture inside dialogue.
- When a speech quotes Scripture as poetry, the First level continuer `“` is repeated at the head of the first `\q1` line (e.g. Matthew 2:6 `\q1 “ ‘Oro iu, Betliem…`); the following `\q2`/`\q1` lines of the same poem carry no mark.
- **Continuer required at:** `p p/q1 m/q1 pi b/q1` — every `\p` inside a speech, a `\q1` that follows `\p`, `\m` or `\b`, and every indented `\pi` inside a speech, whatever comes before it (a `\s1` heading, another `\pi` or anything else).
- Phase A text contains no apostrophes, so the `’` collision described under Runda does not arise in Tamba.

Lesson 2 also uses a second practice project, **Runda** (`RUNDA`), for the guillemet and apostrophe exercises:

| Level | Name | Opening mark | Unicode | Closing mark | Unicode |
|-------|------|-------------|---------|-------------|----------|
| First level | Primary speech | `«` | U+00AB | `»` | U+00BB |
| Second level | Embedded speech | `‘` | U+2018 | `’` | U+2019 |
| Third level | — | *(not used)* | | *(not used)* | |

**Additional facts about Runda quotation style:**

- First level uses a Quote Continuer at new paragraph: `«` (U+00AB) is repeated at the start of each new `\p` paragraph of a continued speech.
- Second level has no continuer.
- Poetry quoted inside speech (Matthew 2:6, 4:6, the Beatitudes 5:3–10) does **not** repeat the continuer on `\q1` lines — the poem opens straight into the Second level `‘`, or simply runs on.
- **Continuer required at:** `p` — nothing else, because the text carries continuers only at `\p`. Listing `p/q1` produces "Expected continuers [«] are missing" at every quoted poem.
- Runda's text uses `’` (U+2019) as an apostrophe throughout — word-medial (*don’t*) and word-final possessive (*righteousness’ sake*, Matthew 5:10) — so it collides with the Second level closing mark. That is deliberate: Exercise 2.3 is built on it.

Keep these reference tables open as you work through Lessons 1–4. The scenario bank introduces three further practice projects, each with its own conventions table.

---

## Quick Reference — Unicode Characters Used in This Course

| Character | Unicode | Name | How to enter in Paratext |
|-----------|---------|------|--------------------------|
| `«` | U+00AB | Left-pointing double angle quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `»` | U+00BB | Right-pointing double angle quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `“` | U+201C | Left double quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `”` | U+201D | Right double quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `‘` | U+2018 | Left single quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `’` | U+2019 | Right single quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `‹` | U+2039 | Single left-pointing angle quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `›` | U+203A | Single right-pointing angle quotation mark | Dropdown (▼) in Quote marks tab, or paste from Quick Reference |
| `—` | U+2014 | Em dash | Dropdown (▼) in Quote marks tab, or type `2014` then press Alt+X |
| `"` | U+0022 | Quotation mark (straight) | Standard keyboard — avoid using as a quote mark |
| `'` | U+0027 | Apostrophe (straight) | Standard keyboard — avoid using as a quote mark |

---

## Glossary

**Check scope**
The portion of the project the Quotation check examines — a single book, a chapter range, or the entire project. Limiting scope to one book during configuration makes results manageable.

**Configuration problem**
A check result caused by a gap or error in the Quote marks tab or Quotation types tab rather than by a mistake in the translation text. Fix by adjusting the configuration; do not edit the text.

**First level / Second level / Third level**
The nesting depth of a quotation. First level is primary speech; Second level is speech embedded within a First level quotation; Third level is speech embedded within a Second level quotation. Each level has its own Opening, Quote Continuer at new paragraph, and Closing characters on the Quote marks tab.

**Label tooltip / help pane**
In the Quote marks tab, the yellow help pane at the bottom of the dialog shows a description when you hover over any row or column label (such as “Opening” or “Quotes within Quotes (Second level)”). Use this to understand what a field does. To verify the actual character in a cell, click in the cell and press **Alt+X** to show its Unicode code, then press **Alt+X** again to switch it back. This is the reliable way: look-alike characters can't be told apart by their shape. Don't skip the second press: if you click OK while the cell shows the code (for example `203A`), Paratext saves that text as the quote mark. To check the characters in the text itself, use the **Punctuation inventory** or **Characters inventory**: the upper pane lists each character with its Unicode value in a column of its own, always visible. The Example preview at the bottom of the dialog shows how the marks sit together, but only as shapes, so it can't confirm which character a cell holds.

**Opening mark / Closing mark**
The characters that begin and end a quotation at a given level. These are entered per-level in the Quote marks tab.

**Project note**
A note attached to a verse (☰ > Insert > Project note..., or via the notes list at ☰ > Tools > Notes List...). Use Project Notes to document residual check results that configuration cannot eliminate, so a consultant reviewer can see they were examined deliberately.

**Quote Continuer at new paragraph**
A character placed at the start of a new paragraph to signal that a speaker’s speech from the previous paragraph continues. Entered in the middle column of the Quote marks tab grid. Paratext's defaults fill it at every level; set it to *none* at any level where the language doesn't repeat a mark at the head of a continued paragraph.

**Quote marks tab**
The first tab of the Quotation Rules dialog (☰ > Project settings > Quotation Rules). Contains a three-row, three-column grid for entering the Opening, Quote Continuer at new paragraph, and Closing characters at each nesting level, plus additional checkboxes below the grid (hover labels for descriptions), an Example preview section showing the configured marks in context, and the **Copy quote mark settings...** button (which copies the whole Quote marks tab from another project, **Continuer required at** list included; afterwards check the cells and the list, since the Example may still show the old project's marks). A new project opens with Paratext's defaults already in the grid (see [The Practice Projects](#the-practice-projects)).

**Quotation Rules**
The Paratext dialog (under the project menu **☰ > Project settings > Quotation Rules**) where both the Quote marks tab and the Quotation types tab are configured.

**Quotation types check**
A Paratext check (separate from the basic Quotation check) that verifies whether quotation marks appear or are absent according to the semantic type of speech in each verse. Configured on the Quotation types tab. Must be enabled by a project administrator; once enabled, it has its own **Quotation types** box in Run basic checks, which must be ticked for its results to be reported. Any team member can then run it, but only an administrator can change its settings.

**Quotation types tab**
The second tab of the Quotation Rules dialog. Lists seven semantic speech categories (Normal, Quotation from another source, Self quote, Continued quotation, Potential, Indirect, Hypothetical). For each type you choose Use quote marks, Never use quote marks, or Quote marks are optional.

**Real error**
A check result where the translation text genuinely has a missing, extra, or wrong-level quotation mark. Fix by editing the verse directly. On a live project a real error goes back to the translation team, who decide the correction; it isn't yours to rewrite. In this course's practice projects you make the edit yourself.

**Unicode code point**
A unique number assigned to every character in the Unicode standard, written as U+ followed by four to six hex digits (e.g., U+00AB for «). Use the code point — not the visual appearance — to confirm that the correct character is entered in the Quote marks tab.

**USFM marker**
A tagged code in Paratext’s text format (Unified Standard Format Markers) that identifies the role of a paragraph or span — for example \p (body paragraph), \q (poetry line), \v (verse).

**Word-medial punctuation**
A setting in ☰ > Project settings > Language Settings > Other Characters tab. Any character listed here is treated as part of a word when it appears between two alphabetic characters — genuinely useful for punctuation that isn't otherwise a quote mark. It does **not**, however, resolve the case it looks built for: when a character serves as both a closing quotation mark and an apostrophe (e.g., U+2019 ’), the quotation checker keeps flagging in-word instances as unclosed quotation marks even after the character is added here. That specific collision has no configuration fix — verify each flagged instance is a genuine apostrophe and document it rather than continuing to adjust settings.
