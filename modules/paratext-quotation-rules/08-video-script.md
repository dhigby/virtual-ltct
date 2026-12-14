# Video script

Companion recording script for the course **Configuring Quotation Rules in Paratext**.
This is an orientation/overview video: a screen-capture walkthrough that shows learners
the shape of the tool and the workflow before they sit down and do the hands-on lessons.
It is **not** a full read-aloud of the lessons — the detailed, click-by-click exercise
work happens in the numbered lesson files, where learners can pause and work at their own
pace. The recording happens outside this repo; hosting the video externally and linking it
from the course in Moodle is a separate human step.

**Estimated runtime:** 13-15 minutes (overview companion to a multi-hour hands-on course).
**Companion lesson file(s):** `01-what-the-quotation-check-does.md` through
`05-scenario-bank.md` — one orientation segment per lesson.

## Overview / cold open

> Runtime target: ~60-90 seconds. Open on a live screen recording, not a title slide.

**On-screen:** Screen recording of the `TAMBA` project, freshly received and untouched, so
its Quotation Rules are still Paratext 9.5's defaults. The **Run basic checks** dialog is
open with **Quotations** ticked (and nothing else) and **Choose Books** set to all NT books
in the project. The presenter clicks **OK**, and the results panel lists five results, all
in John 17 — at 17:1, 17:6, 17:13, 17:20 and 17:24 — each reading *"Opening quote mark found
without matching closing quote mark: “"*. Hold on the list long enough for all five to
register. Do not open the verses. (This is the state captured in
`assets/ss-01-run-basic-checks.png` and `assets/ss-01-default-results.png` — record it live.)
Optional lower-third over the list: **Text: correct. Settings: Paratext's defaults.**

**Voiceover:** "Here's a message you'll get on a real project. The team lead says the
quotation check found five places in John 17 where they forgot to close a speech, and asks
whether they should add the closing marks. This is what they're looking at: five results,
all in John 17, each one saying a speech was opened and never closed. They look like five
real mistakes, but they aren't. The text is correct. What's wrong is the settings. This
project still has the Quotation Rules Paratext gives every new project. Nobody on the team
chose them, and they don't describe how this team writes. If the team adds five closing
marks, they've changed correct Scripture to satisfy settings nobody chose. Over the next
few minutes I'll show you the two settings that turn this check into a list you can trust.
Then you'll set them up yourself."

## Script

### Segment 1 — Why a check on the defaults can't be trusted yet (companion to Lesson 1)

> ~2 minutes. Concept framing. Keep it fast — this is the "why," the lesson carries the "how."

| On-screen | Voiceover / talking points |
| --- | --- |
| Reopen the **Run basic checks** dialog (it closed when OK was clicked in the cold open). Hover over the yellow help pane at the bottom of the dialog so its text is legible on screen. | "See this yellow help pane? It says the accuracy of the check depends on the information you've given it. That's the whole story. The check is only as good as the settings it's reading." |
| Cancel the dialog. Open **☰ > Project settings > Quotation Rules**, **Quote marks** tab, on `TAMBA` without changing anything: `“ “ ”` at First level, `‘ ‘ ’` at Second level, `“ “ ”` at Third level, and **Continuer required at** reading `p p/q1 b/q1`. (State shown in `assets/ss-02-quote-marks-tab-defaults.png`.) Click **Cancel**. | "And here's the trap. This tab isn't empty. Every new project in Paratext 9.5 starts with these marks: curly double quotes, curly single quotes inside them, and a default list down here. So the check runs and reports results, and everything looks set up. But Paratext chose these settings, not the translation team. Until someone compares every cell with the team's own conventions, the check is measuring their text against somebody else's rules." |
| Cut to a simple two-box slide: **1. Quote marks tab — which characters are quote marks, and at what level.** **2. Quotation types tab — when marks are expected.** | "Quotation Rules has two tabs, and each one drives its own check. The Quote marks tab tells the Quotations check which characters in your text actually are quotation marks, and at which nesting level. The Quotation types tab drives a separate Quotation types check: for each kind of speech, whether marks should be there, should never be there, or don't matter. Both tabs have to describe the team's conventions before the results mean anything." |
| Three-line slide: **A few plausible results — TAMBA: 5** / **A flood — RUNDA: 1110** / **A false silence — MENDA: "No errors found"**. On the second line, cut briefly to the `RUNDA` results panel at the defaults showing the 1110 count (`assets/ss-02-runda-default-results.png`); on the third, cut briefly to a live run on `MENDA` at the defaults returning *"No errors found"*. Return to the slide. | "Defaults mislead you in one of three ways. You get a few plausible results, like the five you just saw. Or you get a flood: Runda, which you'll meet in Lesson 2, reports more than a thousand. Or you get a false silence: Menda's text is full of dialogue, but none of its marks are in the defaults, so the check doesn't recognize anything as a quote mark and says 'No errors found'. That isn't a clean bill of health. It means the check isn't recognizing anything. Five results, a thousand, or none, you can't trust any of them until the settings match the team's conventions. Once they do, anything that still points at the text goes back to the translation team as a question. Changing the text is their call, not yours." |

### Segment 2 — The Quote marks tab (companion to Lesson 2)

> ~3.5 minutes. The heart of the video. Show the navigation and the grid; do NOT walk every cell for every level — show the pattern once.

| On-screen | Voiceover / talking points |
| --- | --- |
| Live navigation: click the project menu **☰ > Project settings > Quotation Rules**. (State shown in `assets/ss-02-project-menu-quotation-rules.png`.) Land on the **Quote marks** tab, still showing the defaults. | "Here's the first tab. Project menu, Project settings, Quotation Rules, and the Quote marks tab. This is where you tell Paratext the characters." |
| Slow pan across the three-by-three grid, still at the defaults. Highlight the three rows, then the three columns. (Layout in `assets/ss-02-quote-marks-tab-defaults.png`.) | "Three rows are your nesting levels: first-level speech, a quote inside a quote, and a quote inside that. Three columns: the Opening mark, the Quote Continuer at a new paragraph, and the Closing mark. The middle column answers one question: when a speech runs across paragraphs, does this language repeat a mark at the head of each new paragraph? Your job here isn't to fill in a blank grid. You compare every cell with the team's conventions and change the ones that don't match. For Tamba, the whole first level already matches. Tamba repeats its opening mark at each new paragraph, and so does the default. But Tamba repeats nothing at the second and third levels, and the defaults do, so those two continuer cells have to change." |
| Click the dropdown arrow (▼) on the Second level **Quote Continuer at new paragraph** cell so the list appears, and select *none*. Hold a beat on the Third level continuer cell, which Paratext sets to *none* at the same time; don't set it separately. Click into the First level **Opening** cell and press **Alt+X** so the cell shows its Unicode code, then press **Alt+X** again to switch it back to `“`. Then show the **Example** preview at the bottom reading `“…‘…’…”`. | "Choose characters from the dropdown on each cell rather than typing them. The exceptions are the Continuer required at list, and an alternate mark typed after a vertical line, which you'll meet in the Waku scenario. Choosing *none* counts as a change too, and Paratext sets the Third level continuer to *none* along with the Second. A cell you didn't look at is still Paratext's choice, not the team's. The dropdown and the Example preview show only shapes, so neither can tell look-alike characters apart. To confirm a character, click in the cell, press Alt+X to see its code, then Alt+X again to switch it back. Use the Example to check that the marks sit together in the order you expect." |
| Click into the **Continuer required at** field and replace `p p/q1 b/q1` with `p p/q1 b/q1 pi m/q1`. Click **OK**. | "This small field matters far more than its size suggests. The continuer cell tells the check *which* character continues a speech. This list tells it *where* to expect that character, by naming the paragraph markers. You build the list by looking at where the project's text actually carries the continuer. Lesson 2 shows you how." |
| Re-run the Quotations check on `TAMBA`, all NT books with **Choose Books**. The panel reads *"No errors found"*. | "Same project, same text, nothing typed into Scripture, and the five John 17 results are gone. One more thing, though: a clean check on its own doesn't prove the settings are right. The check can only report what the current text happens to trip over. Adding that one `pi` entry to the list is enough on its own to clear all five, even with the second- and third-level continuer cells still on Paratext's defaults, which are wrong for Tamba. The check would have gone quiet with them still wrong. Set what the team's conventions say, and don't stop just because the check says No errors found." |
| Brief cut back to the `RUNDA` results panel at the defaults (`assets/ss-02-runda-default-results.png`), holding on the 1110 count and the repeated rows reading *"Closing quote [ ’ U+2019 ] found as a word medial character. Sometimes caused when a closing quote is incorrectly used as an apostrophe"*. Optional lower-third: **767 of 1110 — one message.** Then cut to the Runda Quote marks tab after correction, showing guillemets and a filled First level Continuer cell. (`assets/ss-02-runda-quote-marks.png`.) | "Different language, same grid. Remember Runda's flood at the defaults: 1110 results. Read the messages, not the count. 767 of them are this one message, a closing quote found as a word-medial character. In this text the same character, U+2019, is used for more than quotation marks, so most of the flood is that one message, repeated. On the tab itself, Runda uses French quotation marks, and like Tamba it repeats its opening mark at each new paragraph, so its continuer cell holds « instead of “. None of those were in the defaults either. The tab doesn't change from language to language. Only the characters do." |
| Cut to Language Settings: **☰ > Project settings > Language Settings > Other Characters** tab, with `’` in the **Word-medial punctuation** field, warning icon visible. (`assets/ss-02-language-settings-other-chars.png`.) | "That repeated message is a gotcha that traps almost everyone, and it doesn't play out the way you'd expect. If your closing single quote is U+2019, and the same character is also used as an apostrophe inside words, the check reads every apostrophe as a stray closing mark. This field, Word-medial punctuation under Language Settings, Other Characters, looks built for exactly this case. Add the character here, save, run a fresh check, and the apostrophes are still flagged. That's confirmed on Paratext 9.5: once a character is set as a quote mark, this setting doesn't override it. No setting fixes this one. The skill is recognizing it, confirming each one really is an apostrophe, and documenting it instead of hunting for a fix. A different apostrophe character would remove the collision, but that's an orthography decision for the translation team, not for you." |

### Segment 3 — The Quotation types tab (companion to Lesson 3)

> ~2.5-3 minutes. Concept + the two custom changes + one fresh run. Don't recite all seven types on camera.

| On-screen | Voiceover / talking points |
| --- | --- |
| Click the **Quotation types** tab. Show the seven type rows and the Recommended/Custom controls at the top. (`assets/ss-03-quotation-types-tab.png`.) | "Now the second tab, Quotation types. This one isn't about characters at all, it's about meaning, and it drives its own check. For each of seven kinds of speech, you tell Paratext to expect marks, never expect marks, or not care." |
| Point to the **Use recommended settings** control, dimmed along with the rest of the tab, then tick the enable checkbox at the top, **Enable the Quotation types check in Run basic checks**, so the controls become available. | "A new project starts on Use recommended settings, with the check itself switched off. For many projects the recommended settings are a fair baseline, but they're still Paratext's choice, so check them. Notice that everything here is dimmed. Only a project administrator can configure this tab, and the first step is the enable checkbox at the top: nothing else can be changed until it's ticked. Once that's saved, the check gets its own Quotation types box in Run basic checks, and you tick that box to see its results." |
| Switch to **Custom settings** and change two rows — **Quotation from another source** to **Quote marks are optional**, and **Continued quotation** to **Use quote marks**. Point out the two rows that are left alone: **Self quote**, which already defaults to Use quote marks, and **Indirect**, which stays at its recommended **Quote marks are optional**. Click **OK**. | "You only switch to Custom settings when the language does something different, and you check every row, because the defaults don't always match what you'd guess. In our Tamba project, two types need to change. Self quote turns out to be right already, so we leave it. Indirect stays on optional as well: Tamba's text marks some reported speech and not the rest, so neither Use nor Never would fit. That's the pattern: start from the recommended settings, and use custom settings for the differences the team has confirmed. Check against the real project, don't assume." |
| Run the check fresh on `TAMBA` from **Run basic checks**, with both **Quotations** and **Quotation types** ticked. The results panel lists 12 results. Hold on the count and on the word *possibly* in the messages. Do not open the verses and do not edit the text. (Record this live. No screenshot of this state exists in `assets/` and none is required; if a still is wanted, it is a **new capture for Kevin**.) | "Now run the check with both boxes ticked. On the recommended settings, Tamba showed 25 results. With those two changes it shows 12. Don't try to drive that number to zero. What's left are 'possibly' messages, places where the check can't be sure. Group them by message and take them to the translation team to review. You don't edit the text to clear them." |

### Segment 4 — Reading and clearing results (companion to Lesson 4)

> ~2.5 minutes. Teach the mental model: real error vs. configuration problem. This is the payoff.

| On-screen | Voiceover / talking points |
| --- | --- |
| Switch to `TAMBAB`, the Phase B copy of Tamba. Run the check on all books with **Quotations** ticked and nothing else in **Run basic checks** (leave **Quotation types** unticked), so the panel is headed *Checks run: Quotations*. Show the short results panel with one result highlighted and the verse open alongside it. (`assets/ss-04-results-with-highlight.png`.) | "For the last lesson you switch to a copy of Tamba that's already configured, with a few deliberate errors added to the text. Run the check and look at the difference. It's a short list now, and every result means something. This is a list you can actually work through." |
| Slide: **Real error → fix the text.** / **Configuration problem → fix the settings.** | "Every result is one of two things. A real error means the text really does have a missing, extra or wrong mark, and the verse gets corrected. On a live project, that correction goes through the translation team. A configuration problem means the check has exposed a gap in your settings. You fix the Quote marks tab or the types tab, and you do NOT edit correct text to make the warning go away." |
| Screen: point to a message that repeats across many verses, versus a one-off message. | "A quick tell: the same message on lots of verses usually means a configuration gap. A one-off usually means a real error in that one verse. Work from the top down, run the check fresh after each batch, and watch the count fall." |
| Show the final results panel: one result left, the Romans 1:1 apostrophe. (`assets/ss-04-final-results.png`.) | "The goal is zero results you still need to act on. Get Matthew clean first, then expand one book at a time. Zero doesn't mean the text is perfect. It means every result has been looked at and dealt with on purpose, and any that can't clear, like that apostrophe, are verified and documented. That's what a consultant is trusting when they pick up the book." |

### Segment 5 — Applying it to any language (companion to the scenario bank)

> ~1.5 minutes. Motivate the scenario bank without solving it. Show one striking edge case.

| On-screen | Voiceover / talking points |
| --- | --- |
| Cut to the Menda Quote marks tab after correction, Second level showing `›` opening and `‹` closing, with the Example preview confirming the nested order. (`assets/ss-05-menda-quote-marks.png`.) | "Once you know the workflow, it's the same four steps for any language, however unusual its marks. Here's Menda, the project that said 'No errors found' at the defaults. Its second level opens with a right-pointing single French quotation mark and closes with a left-pointing one, the reverse of what your eye expects. Get them backwards and the check fires on every embedded quote. The Example preview at the bottom is how you catch that before you click OK." |
| Slide listing the three scenario languages: **Velna (guillemets), Menda (reversed nesting), Waku (two ways to open a quote — stretch).** Under Waku, show the two opening marks with their code points: `“` U+201C and `—` U+2014. At "Set it up properly," briefly cut to the Waku results panel on a correctly configured project, showing the single result at Mark 2:11 reading *"Opening quote mark found without matching closing quote mark: —"* (`assets/ss-05-waku-mrk-2-11.png`; crop to the results panel), then return to the slide. Do not open the verse. | "In the scenario bank you'll do two of these on your own, and a third if you want a stretch. Each project starts on Paratext's defaults, so run the check first and see which kind of misleading result you get. Then compare, correct, check and triage. There's French quotation marks, that reversed nesting, and, if you want a stretch, a language with two ways to open a quote: a curly double quote, or an em dash as an alternate mark. At the defaults, Waku's check floods with second-level results, and by now you know the question to ask: where did its first level go? Set it up properly and the check finds one result. This time it points at the text, not the settings, so it's a question for the translation team. In the practice project, their answer is a missing paragraph break, and once it's added the check comes back clean. Telling those two apart is the skill." |

## Call to action / close

> ~45 seconds.

**On-screen:** Return to the final results panel from Segment 4: one result left, the
Romans 1:1 apostrophe (`assets/ss-04-final-results.png`). End on a simple closing slide:
**Lessons 1-4 → Scenario Bank → submit to your mentor.**

**Voiceover:** "That's the whole process. Compare the defaults with the team's conventions,
correct the marks, set the rules, run the check, and triage every result. Clear it to zero
where the language allows, and document what's left in a Project Note where it doesn't.
You've seen it, now build it. Open Lesson 1 and work through the four hands-on lessons on
the practice projects at your own pace. Each one has discovery prompts and an answer key to
check yourself against. Then take on the scenario bank. When you've configured Velna and
Menda, and Waku if you take on the stretch, send your configurations and answers to your
mentor for review. See you in Paratext."

## Notes for the presenter

- **This is an orientation, not a tutorial.** Resist the urge to complete every exercise
  on camera. The lessons are where learners do the clicking; the video's job is to make
  the tool and the workflow familiar so they aren't lost when they start. If any segment
  runs long, cut demo depth, not the concept framing.
- **Recording order and project state.** Every practice project arrives at Paratext 9.5's
  default Quotation Rules. Record the cold open, the Segment 1 Quote marks tab pan, and
  the first two rows of Segment 2 on a freshly received, unchanged `TAMBA`, *before*
  making any of the Lesson 2 changes. The RUNDA (1110) and MENDA ("No errors found") cuts
  in Segment 1 also need those projects unchanged. The Segment 2 "No errors found" run on
  `TAMBA`, and the corrected Runda and Menda tabs, come only after following Exercise 2.1
  (and Exercise 2.2 / Scenario B) exactly. Segment 4 uses `TAMBAB`, not `TAMBA`.
- **Never imply the text is wrong in the cold open.** The five John 17 results come from
  the default settings, and Tamba's text there is correct. Don't add, delete or retype any
  mark in the text on camera to make a result go away, and don't open the John 17 verses
  or describe their content. The point is what the *tool* is reading, not the language.
- **Say "Paratext's defaults", not "the team's settings".** The defaults are what every new
  project gets. Never describe them as a choice the translation team made, or as a
  "configured" project.
- **Per-lesson clips.** If a full click-by-click walkthrough of a lesson is wanted later,
  record it as a separate short clip per lesson rather than bloating this overview past
  ~15 minutes.
- **Terms to show on screen (not just say):** define *real error* vs. *configuration
  problem* with the Segment 4 slide, and put the Unicode code points (U+201C, U+2019,
  U+00AB, U+203A, U+2039, U+2014) on screen wherever you name a character — the visual
  glyphs are easy to confuse and the code point is the ground truth. You can't tell which
  character sits in a Quotation Rules cell by its shape: if you need to confirm one on
  camera, click into the cell and press **Alt+X** to show its code point, then **Alt+X**
  again to switch it back.
- **Quoting Paratext messages on screen.** Where a lower-third or cue shows a message
  verbatim, copy Paratext's exact format, including the spaces inside the brackets — e.g.
  *"Closing quote [ ’ U+2019 ] found as a word medial character…"*. In the voiceover,
  paraphrase it ("a closing quote found as a word-medial character") rather than reading the
  brackets and code point aloud.
- **Live-demo caution:** drive character entry with the dropdown (▼) on camera — it models
  the habit the course teaches and avoids accidentally entering a straight quote. Two
  things are typed. One is the **Continuer required at** list; type it exactly as given,
  with single spaces. The other is an alternate mark, typed after a vertical line `|`, as
  Scenario C does for Waku's First level Opening cell (`“|—`, a curly opening quote or an
  em dash) and its First level Closing cell (`”|`, a curly closing quote or no mark at
  all); this video names it but doesn't demonstrate it. In the Segment 2 **Alt+X** demo, don't skip the
  second press: if you click OK while the cell shows the code, Paratext saves that text as
  the quote mark.
- **Showing a changed result.** After changing a setting, either click **Rerun** on the open
  results panel or close the panel and run the check again from **Run basic checks**. Both
  pick up the change. If a **Save Edits** box appears (Yes / No / Cancel), the results don't
  refresh until you answer it. Click **Yes**, which saves and refreshes. **No** undoes all
  changes. The box follows a text edit, and nothing in this video edits text, so you're
  unlikely to see it.
- **Pronunciation / naming:** Tamba, Runda, Velna, Menda and Waku are course names for
  practice projects built from real languages' text; say them plainly. Don't name, describe or
  make claims about the real languages behind them, and don't read any of the text aloud.
- **Screen legibility:** the yellow help pane (Segment 1), the five John 17 result
  rows (cold open), the Example preview and the Continuer required at field (Segment 2),
  and the reversed guillemets (Segment 5) are small UI details — zoom or crop the
  recording so they read clearly at video resolution.
- **Which boxes are ticked in Run basic checks.** The cold open, Segment 2 and Segment 4
  runs have **Quotations** ticked and nothing else. Only the Segment 3 run ticks both
  **Quotations** and **Quotation types**, and it comes after the Segment 2 changes and the
  two Segment 3 changes are saved on `TAMBA`. Its 12 results are not a target to clear:
  don't edit text or keep adjusting settings on camera to bring the count down, and don't
  open the verses. If your run shows a different count from 12, flag it to the lesson
  author rather than changing the narration.
- **Do not present the recommended-settings values as authoritative.** Say "your Paratext
  build shows the recommended defaults" rather than reading a fixed table — the exact
  defaults should be confirmed against the learner's actual 9.5 build.
- **Gaps flagged (not filled here):** this script assumes the screenshots
  `ss-*.png` in the course's `assets/` folder reflect current Paratext 9.5 UI. If the recording
  reveals the UI has drifted, flag it to the lesson author rather than re-editing lesson
  content from the recording.
