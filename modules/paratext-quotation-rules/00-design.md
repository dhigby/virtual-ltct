# Course Design Document

> **Retro-fit note.** This design document was reverse-engineered from content that was
> drafted and Cypher-delivered *before* the production pipeline existed. It exists to bring
> the course into the pipeline (opt into CI, document objectives ⇄ assessment alignment). The
> content already exists in the numbered lesson files; this doc records the design those
> lessons *actually* implement. Design approval (stage 2) is complete; SME fact-check
> (stage 5) passed on 2026-11-27 (Jenni Beadle, on the tracker issue).

## Course overview

| Item | Description |
| --- | --- |
| **Title** | Configuring Quotation Rules in Paratext |
| **Competencies addressed** | Translation Tools |
| **Target outcome level** | 2 - With Assistance |
| **SME(s) consulted** | Jenni Beadle — retro-fit, so no design-stage SME interview; SME fact-check (stage 5) from early October 2026, passed on 2026-11-27 |
| **Design status** | Approved by Jenni Beadle on 2026-09-28 |

Source component: `competencies/translation-tools.md` §2.0 Translation Tools —
*1 - Has Knowledge: "Can use translation tools and troubleshoot issues that arise."* The
course takes a learner who can navigate Paratext to the point of independently configuring
and troubleshooting one specific check (Quotations), which is squarely `2 - With Assistance`.

## Learning objectives

| # | Objective | Source | Assessed by |
| --- | --- | --- | --- |
| 1 | Learner can explain why the Quotation check produces no trustworthy results before it is configured, and name the two Quotation Rules tabs that must describe the team's conventions: the Quote marks tab, which drives the Quotations check, and the Quotation types tab, which drives the separate Quotation types check. | Translation Tools §2.0 (use/troubleshoot) | Quiz §1; Lesson 1 exercise 1.1 |
| 2 | Learner can enter the correct opening/closing quote-mark characters for each nesting level on the Quote marks tab and verify them via the Example preview. | Translation Tools §2.0 | Quiz §2; Lesson 2 exercises 2.1–2.2 |
| 3 | Learner can configure the Quote Continuer at new paragraph **together with the Continuer required at marker list** (deriving that list from the paragraph markers the project actually uses), explain why the continuer character alone does nothing without the list, and recognize the word-medial apostrophe conflict as a confirmed limitation Language Settings cannot resolve when the character is also a quote mark. | Translation Tools §2.0 (troubleshoot) | Quiz §2; Lesson 2 exercises 2.1–2.2 (continuer + required-at list), 2.3 (apostrophe) |
| 4 | Learner can configure each of the seven Quotation types for a given language's conventions and distinguish recommended vs. custom settings. | Translation Tools §2.0 | Quiz §3; Lesson 3 exercises 3.1–3.2 |
| 5 | Learner can classify a check result as a real error or a configuration problem and take the correct corrective action for each. | Translation Tools §2.0 (troubleshoot) | Quiz §4; Lesson 4 exercise 4.1 |
| 6 | Learner can work a result set to zero actionable errors, book by book, without erasing correct text. | Translation Tools §2.0 | Quiz §4; Lesson 4 exercise 4.2 |
| 7 | Learner can apply the full inventory → rules → check → triage workflow independently to an unfamiliar language, including edge cases (guillemets, reversed nesting, em-dash). | Translation Tools §2.0 | Quiz §5; Scenario bank A/B/C |

## Module breakdown

One row per numbered lesson file. Each stays ≤ 90 minutes.

| File | Topic | Objectives covered | Estimated minutes |
| --- | --- | --- | --- |
| `01-what-the-quotation-check-does.md` | What the check does and why configuration matters | 1 | 30 |
| `02-setting-up-quote-marks.md` | The Quote marks tab; nesting levels; continuer + Continuer required at list; apostrophe conflict | 2, 3 | 90 |
| `03-configuring-quotation-types.md` | The Quotation types tab; seven types; recommended vs. custom | 4 | 60 |
| `04-interpreting-and-clearing-the-check.md` | Triage: real error vs. config problem; reaching zero | 5, 6 | 75 |
| `05-scenario-bank.md` | Applied practice: three unfamiliar languages (Velna, Menda, Waku) | 7 | 90 |
| `06-mentor-guide.md` | Facilitator notes: project setup, phasing, error seeding | — | — |
| `07-quiz.md` | Assessment | 1–7 | 25 |
| `08-video-script.md` | Recording script for the overview video (delivered via self-hosted Moodle) | — | — |
| **Total learner seat time** | | | **~370** (course runs longer than the 270-min guide; each lesson stays within the 90-min cap) |

## Assessment plan

A 20-question quiz (80% = 16/20 to pass) covers objectives 1–7, grouped into five sections
matching the five lessons — a mix of recall, scenario application, and true/false. The
scenario bank (three independent language scenarios, ~30 minutes each) exercises objective 7
as applied practice; Scenario C (Waku) is an optional stretch. Each lesson also
carries a short set of formative "check your understanding" questions inline; the graded
assessment is the consolidated quiz.

## SME knowledge notes

_Retro-fit — no formal SME interview was conducted for this design. The content encodes the
following field knowledge (to be confirmed at SME fact-check, stage 5):_

- The apostrophe/closing-quote conflict (U+2019 serving as both) is **not** actually resolvable
  through **Language Settings → Other Characters → Word-medial punctuation** — confirmed
  against real Paratext 9.5 behavior, that setting has no effect once the character is also a
  configured quote mark. The check keeps flagging every genuine apostrophe regardless. This is
  the single most common real-world stumbling block, precisely because the UI suggests a fix
  that doesn't work; the correct handling is to verify and document the result, not chase a
  configuration change.
- The **Quote Continuer at new paragraph** cell does nothing on its own. The check only treats
  a mark at the head of a paragraph as a continuer where that paragraph's marker (or
  previous-marker/marker transition, e.g. `p/q1`) is listed in the **Continuer required at**
  field on the same tab. With the field empty, every continuer is read as a fresh opening mark
  that is never closed, and a long speech such as the Sermon on the Mount produces an unclosed
  quote result at every paragraph — confirmed against Paratext 9.5 (K. Nicholas, 2026-09-03).
  The shipped Tamba Phase B project carries the same entries, as `p p/q1 m/q1 pi b/q1`
  (the order makes no difference to the check); Lesson 2 has the learner enter
  `p p/q1 b/q1 pi m/q1` on Phase A so Lesson 3's expected results are reproducible. The
  list is derived from where the project's text actually places continuers, not from a fixed
  catalogue: Runda quotes poetry inside speech without repeating `«` on the `\q1` line, so its
  list is `p` alone, and adding `p/q1` produces "Expected continuers [«] are missing" at
  Matthew 2:6 and 4:6 (confirmed 2026-09-08). Too short a list yields unclosed-quote cascades;
  too long a list yields missing-continuer results. With grid and list both entered on a fresh
  Tamba Phase A and the Quotation types check still disabled, the Quotations check on all books
  returns "No errors found" (confirmed 2026-09-08) — so Lesson 2 ends at zero, and Lesson 3's
  Continued-quotation claim is only testable once the types check is enabled.
- The **Quotation types** check is a separate, administrator-enabled check that only checks
  first-level quotes in non-Deuterocanonical books.
- The practice projects (TAMBA, RUNDA, VELNA, MENDA, Waku) start at Paratext 9.5's
  **default** Quotation Rules, not blank — a new project saves these defaults when it is
  created (verified; the basis of the 2026-10-12/13 rewrite). Quote marks (Opening /
  Continuer / Closing): First level `“ “ ”`, Second level `‘ ‘ ’`, Third level `“ “ ”`;
  Continuer required at `p p/q1 b/q1`; Quotation types at **Use recommended settings**.
  TAMBAB (Phase B) instead starts with Tamba's configuration. Two related behaviors:
  **Copy quote mark settings...** copies the whole Quote marks tab, Continuer required at list
  included, though the Example box may still show the old project's marks afterwards
  (confirmed against Paratext 9.5, K. Nicholas, 2026-10-22); and Paratext
  refuses an empty Continuer required at list while any continuer is set ("Cannot be blank
  if any Quote Continuer is specified.").
- The practice projects use real languages, adapted for the course (decided 2026-10-09,
  replacing the earlier plan of ISO 639-3 private-use codes): each keeps its real language
  setting in Paratext under a course name, with quotation conventions defined by the course.
- Recommended-settings defaults shown in the course should be re-verified against the
  learner's actual Paratext 9.5 build before being relied on as exact.
