# Scenario Bank — Language Scenario Practice

**Estimated time:** 90 minutes

> Three independent scenarios, roughly 30 minutes each. Scenarios A and B are core practice;
> **Scenario C (Waku) is an optional stretch** for learners who complete A and B
> confidently. Do them in any order. Each uses its own practice project — see the
> [mentor guide](06-mentor-guide.md) for how the facilitator distributes them.
>
> **NOTE:** If `VELNA`, `MENDA` or `Waku` isn't in your **Paratext > Send/Receive projects...**
> list, your mentor hasn't added you to it yet. Contact your mentor before starting that
> scenario, and don't do it in another project.

**Learning objectives:** By the end of this scenario bank you will be able to apply the complete inventory + rules + check + triage workflow independently to an unfamiliar language scenario, including edge cases not covered in Lessons 1–4.

These exercises use three new practice projects. Each has a different quotation style, and each starts where a real new project starts: with Paratext's default Quotation Rules, not the language's conventions. For each scenario follow the same four-step workflow — **inventory → rules → check → triage** — broken into eight concrete actions:

**Inventory**

1. Read the language conventions table.
2. Run the Quotations check on all books once, *before* changing anything, and note what it reports. Then answer the discovery prompts.
3. Open the Quote marks tab and compare every cell with the conventions table. It holds Paratext's defaults (`“ “ ”` at First level, `‘ ‘ ’` at Second level, `“ “ ”` at Third level, Continuer required at `p p/q1 b/q1`).

**Rules**

4. Correct the defaults: change every cell that differs, including continuers and unused levels that must be set to *none*, and the **Continuer required at** list.
5. Configure the Quotation types tab.

**Check**

6. Run the check (start with one book).

**Triage**

7. Triage the results to zero actionable errors.
8. Compare your configuration against the expected answer key.

---

## Scenario A — Guillemet (French style)

**Project:** Velna New Testament (`VELNA`)

**Velna quotation conventions:**

| Level | Opening | Unicode | Closing | Unicode |
|-------|---------|---------|---------|----------|
| First level | `«` | U+00AB | `»` | U+00BB |
| Second level | `‘` | U+2018 | `’` | U+2019 |

No Third level. First level opening mark `«` also appears at the start of continued paragraphs.

**Starting state:** Paratext's defaults. Run the Quotations check on all books before you change anything: it reports **264 results**. Most read "Second-level quote mark found without a preceding first-level quote: ‘"; there are also "Closing quote [ ’ U+2019 ] found as a word medial character" results (Matthew 1:1, for example).

**Discovery prompts:**

- Most of the 264 results say a Second level `‘` has no First level quote around it. Velna's conventions use `‘` only inside `«…»` speech. What does that tell you about whether the check can see Velna's First level marks at the defaults? Is it the text or the settings that needs attention?
- Velna uses `’` (U+2019) as both its Second level closing mark and as an apostrophe. From what you saw in Lesson 2, Exercise 2.3, what will the check do with those apostrophes once Velna is configured, and is there a setting that clears them?
- How would you verify that the text contains `«` (U+00AB) rather than `<<` (two less-than signs)?
- Velna repeats `«` at the head of a continued paragraph. Work out its **Continuer required at** list the way Lesson 2 taught: open a long speech in `VELNA`, such as the Sermon on the Mount, note each paragraph marker inside it where `«` appears at the head, and write the list.

> **Stop here.** Work out the configuration yourself, enter it in `VELNA`, and only then compare
> it with the expected configuration below.

**Expected configuration:**

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|----------------------------------|----------|
| First level | `«` | `«` | `»` |
| Second level | `‘` | *none* | `’` |
| Third level | *none* | *none* | *none* |

**What changes from the defaults:**

- All three First level cells: `“ “ ”` → `« « »`.
- The Second level continuer: clear it from `‘` to *none*.
- All three Third level cells: clear them from `“ “ ”` to *none*, because Velna has no Third
  level.

The Second level Opening `‘` and Closing `’` already match.

Continuation: `«` at First level only. **Continuer required at:** `p b/q1 pi`, in place of the
default `p p/q1 b/q1`. These are the paragraph-marker contexts where Velna's text carries the
continuer. If your list differs, go back to the speech and check each marker you listed (or
left out): does `«` actually appear at the head of that paragraph? Without the right list the
check reads continuers `«` as new opening marks that are never closed, and a long speech floods
with unclosed-quote results.

Word-medial punctuation: leave it empty. As you saw in Lesson 2, Exercise 2.3, once `’` is a
configured quote mark, adding it there has no effect on the check, and Paratext warns about the
collision in both dialogs. Treat the remaining apostrophe results as verified false positives, not something left to configure away. This is also the moment to remember the real fix: on a live translation team's project, you would raise with the team adopting a different, unique apostrophe character — Lesson 2 names `ʼ` (U+02BC MODIFIER LETTER APOSTROPHE) as a concrete option — rather than living with the collision indefinitely. Choosing it is an orthography decision for the translation team and the language community, not for you, and it can come up late, even close to typesetting. Find out who approves orthography changes for the project (in Chad, for example, it is the project's linguist), and don't make the change without that approval. Velna itself keeps `’` for its apostrophes so the scenario still demonstrates the unresolvable case firsthand; the `ʼ` alternative is illustrated in Lesson 2's text, not built into this project.

**Quotation types tab:** Velna needs exactly **one**
change from recommended defaults — **Continued quotation = Use quote marks** (the First level
continuer means a mark is expected at every continued paragraph, same reasoning as Tamba in
Lesson 3). Tamba's other customization was Quotation from another source, for its unmarked
narrator citations. Velna has no such exception, so every other type — Normal, Quotation from another source, Self quote, Potential,
Indirect, Hypothetical — stays at its recommended default.

**Check your work:**

- After configuration, run the check on all books again and compare with the 264 you started from. Read the messages, not just the count: which kinds of result has your configuration cleared, and which are left? The expected configuration gives **3** results, all "Closing quote [ ’ U+2019 ] found as a word medial character…", at Matthew 1:1, Luke 1:1 and John 1:1. Everything else in the 264 has cleared. If you have more, compare your Quote marks tab with the expected configuration before you go on.
- Run the check on Luke. Verify that `«...»` speech boundaries are recognized correctly. Don't expect narrative passages to be free of results: Velna's text uses `’` for more than its Second level closing mark. It also appears inside words, in narrative as well as in speech. That is where the 3 results above come from: "Closing quote [ ’ U+2019 ] found as a word medial character…" at Matthew 1:1, Luke 1:1 and John 1:1. On Luke alone, expect the one at Luke 1:1.
- Confirm that each `’` inside a word is still flagged. That is the expected outcome for this collision, not a sign of a missing setting. You can't read Velna, so verify each one by position and structure, as in [Lesson 2, Exercise 2.3](02-setting-up-quote-marks.md): a `’` between two letters is word-medial; for a `’` at the end of a word, check that the enclosing speech opens and closes where Velna's conventions say it should without it. Then move on. On a live project, any `’` you still couldn't account for would go to the translation team as a question; you don't decide it.
- Confirm the First level Quote Continuer (`«`) at the start of continued paragraphs is not flagged as an unexpected mark.
- Enable the Quotation types check, tick the **Quotation types** box that then appears in Run basic checks, and run it on Matthew, Luke, and John. It should return clean once Continued quotation is set to Use quote marks — this check is separate from the apostrophe results above, which live in the Quotations check and remain regardless.

**✏️ Produce this (a mentor will review it).** Submit:

- a screenshot of the **Quote marks** tab for `VELNA`, with the Continuer required at field visible;
- a screenshot of the **Quotation types** tab for `VELNA`, showing the Enable the Quotation types check box and all seven types;
- a screenshot of the results list from your final check run on all books;
- one sentence per remaining result, saying whether it is a real error, a configuration problem, or neither, and why.

Your mentor can't see your settings any other way, because your project stays on your computer.

---

## Scenario B — Angle-bracket guillemets (French/German style with nesting reversal)

**Project:** Menda New Testament (`MENDA`)

**Menda quotation conventions:**

| Level | Opening | Unicode | Closing | Unicode |
|-------|---------|---------|---------|---------|
| First level | `«` | U+00AB | `»` | U+00BB |
| Second level | `›` | U+203A | `‹` | U+2039 |
| Third level | `«` | U+00AB | `»` | U+00BB |

Note: At Second level Menda uses **single guillemets in reversed order** — the `›` (U+203A, right-pointing) opens the embedded speech and `‹` (U+2039, left-pointing) closes it. This is unusual and easy to get wrong.

At Third level Menda returns to **double guillemets** — `«` opens and `»` closes, the same characters as First level. Third level is rare; John 19:21 is the key example.

**Starting state:** Paratext's defaults. Run the Quotations check on all books before you change anything: it reports **"No errors found."**

**Discovery prompts:**

- Menda's text is full of dialogue, and the check at the defaults says "No errors found." Why isn't that good news? Which of Menda's quote marks appear anywhere in Paratext's default grid?
- Why might it be confusing that the opening mark for Second level is the right-pointing single guillemet? What would happen if you entered it in the Closing field by mistake?
- How would you verify which direction the single guillemet in the text actually points? (Hint: open the **Punctuation inventory** or the **Characters inventory**. The upper pane always shows each character's Unicode value in its own column, so you can read 203A or 2039 there without selecting anything. Select a single guillemet and the lower pane lists the verses where it occurs, and in short verses you can see both marks of the pair. Or place the cursor just after the character and press **Alt+X** (Edit > Show/hide Unicode) to show its code, then press **Alt+X** again to switch it back.)
- Menda's text shows its Second level marks the Menda way round, `«… ›…‹ …»`, but after you configure the project the check flags every Second level mark. What is the most likely cause?
- John 19:21 nests speech three levels deep. What characters does Menda use at the Third level, and what might the check report at 19:21 if the Third level cells are left at the defaults?

> **Stop here.** Work out the configuration yourself, enter it in `MENDA`, and only then compare
> it with the expected configuration below.

**Expected configuration:**

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|----------------------------------|--------|
| First level | `«` | *none* | `»` |
| Second level | `›` | *none* | `‹` |
| Third level | `«` | *none* | `»` |

**What changes from the defaults:** every cell, and the list.

- The six Opening and Closing cells: from the default curly quotes to guillemets.
- All three continuer cells: clear them from `“`, `‘` and `“` to *none*.
- **Continuer required at**: clear it from `p p/q1 b/q1` to empty.

None of Menda's marks are in the defaults, which is why
the check at the defaults recognized no quote marks at all and reported "No errors found."

Continuer required at: empty. Menda has no continuer at any level, so the list has nothing to
require; set it to what the conventions say. Do it in this order: set all three continuers to
*none* first, then clear the list. Paratext won't accept an empty list while any continuer is
still set: a red **!** appears beside the field, its tooltip reads "Cannot be blank if any Quote
Continuer is specified.", and **OK** is disabled.

Continuation: none. Apostrophe handling: not needed — Menda's Quote marks tab does not use U+2019, so no Word-medial punctuation setting is required.

![The Quote marks tab for the Menda project. First level: Opening «, Quote Continuer *none*, Closing ». Second level: Opening ›, Quote Continuer *none*, Closing ‹. Third level: Opening «, Quote Continuer *none*, Closing ». The Continuer required at field is empty. In the Example section, › opens the inner quotation and ‹ closes it.](assets/ss-05-menda-quote-marks.png)

**Quotation types tab:** unlike Tamba (Lesson 3), Menda needs **no customization at all** — leave
it on **Use recommended settings**. With the Quotation
types check enabled, Menda's text passes clean at the recommended defaults (Normal/Quotation
from another source/Self quote = Use quote marks; Continued quotation = Never use quote marks;
Potential/Indirect = Quote marks are optional; Hypothetical = Never use quote marks). Step 5 of
the scenario workflow still applies — open the tab, tick the enable checkbox, and verify with
a check run — but for Menda that verification is the whole task; there
is nothing to change.

**Check your work:**

- Run the check on John (contains clear nested dialogue). Verify that `«...›...‹...»` structures pass without errors.
- If the check fires on every Second level opening mark, the Opening and Closing fields for Second level are likely reversed. Confirm which character is right-pointing (`›`) and which is left-pointing (`‹`).
- After entering Second level, check the Example section at the bottom. If › opens and ‹ closes in the example, you have the correct order. The visual difference between `›` and `‹` is easy to miss — use the Example to confirm the order, and press **Alt+X** in each cell to confirm the character (203A in Opening, 2039 in Closing; press **Alt+X** again to switch it back) before clicking OK.
- John 19:21 contains Menda's rare Third level quotation. Verify it passes once Third level is configured — if 19:21 is flagged, check that the Third level cells really hold `«` and `»`, not the default `“` and `”`.
- Enable the Quotation types check, tick the **Quotation types** box that then appears in Run basic checks, and run it on John. It should return clean at recommended settings with no customization — if it doesn't, re-check your Quote marks tab entries first, since a character-level mistake there is more likely than a genuine need to customize types.

**✏️ Produce this (a mentor will review it).** Submit:

- a screenshot of the **Quote marks** tab for `MENDA`, with the Continuer required at field visible;
- a screenshot of the **Quotation types** tab for `MENDA`, showing the Enable the Quotation types check box and all seven types;
- a screenshot of the results list from your final check run on all books;
- one sentence per remaining result, saying whether it is a real error, a configuration problem, or neither, and why. If the list reads "No errors found.", write one sentence instead on why you can trust it now, when you couldn't at the defaults.

Your mentor can't see your settings any other way, because your project stays on your computer.

---

## Scenario C — Two opening marks at First level (stretch)

**Project:** Waku New Testament (`Waku`)

> **NOTE:** Scenario C is a stretch exercise. Attempt it once Scenarios A and B feel
> comfortable.

**Waku quotation conventions:**

| Level | Opening | Unicode | Closing | Unicode |
|-------|---------|---------|---------|---------|
| First level | `“`, or alternatively `—` | U+201C, alternate U+2014 | `”` (an em-dash quote may have none) | U+201D |
| Second level | `‘` | U+2018 | `’` | U+2019 |
| Third level | `“` | U+201C | `”` | U+201D |

Waku's First level has **two opening marks**: the curly `“` (U+201C) and, as an alternate, the
**em dash** `—` (U+2014). A quote opened with `“` is closed by `”` (U+201D). A quote opened with
`—` may also be closed by `”`, or it may have no closing mark at all: the quote then ends at the
end of the paragraph. Waku uses **no quote continuers** at
any level: a new paragraph inside a speech does not start with a quote mark. Waku's word-medial
apostrophe is `ʼ` (U+02BC MODIFIER LETTER APOSTROPHE), so the Second level closer `’` (U+2019)
creates no apostrophe collision.

Waku's Third level uses `“ ”`, the same marks as its First level. That is allowed, because a
Third level quote never sits directly inside a First level one: there is always a Second level
`‘…’` between them.

> **TIP:** The same marks may be used for alternating levels, just not for one level directly
> inside the other. If Second level used `“ ”` as well, nothing would show which level a `“`
> belonged to, for the check or for a reader.

**Starting state:** Paratext's defaults. Run the Quotations check on all books before you change anything: it reports **202 results**. Most of them (191) read "Second-level quote mark found without a preceding first-level quote: ‘", starting at Matthew 2:6. The other 11 read "Third-level quote mark found without a preceding second-level quote: “" (Matthew 15:5 and Mark 12:36, for example).

**Discovery prompts:**

- Most of the **202 results** say a Second level `‘` has no First level quote around it. In Waku's conventions, `‘` only appears inside First level speech. So where is the First level these `‘` marks belong to? Compare the default grid with Waku's conventions level by level: which of Waku's First level opening marks is missing from the defaults? And why would a `“` inside one of those `‘` quotes then be reported as a Third level mark with no Second level around it?
- Apart from the continuers, which of Waku's Opening and Closing cells already match the defaults? Would you still check each one?
- Waku's First level has two opening marks. The Quote marks tab has one Opening cell per level. How does that one cell hold both?
- Waku has no continuers at any level. What does that mean for the three continuer cells and for the **Continuer required at** list? Remember from Scenario B the order Paratext makes you do it in.
- When the configured check reports a single result in one verse, which is more likely: a real error or a configuration problem? (Lesson 4, Exercise 4.2, the TIP "Real error or configuration problem?")
- You can't read Waku. If a result points at an em dash, what can you check for yourself, and what do you take to the translation team?

> **Stop here.** Work out the configuration yourself, enter it in `Waku`, and only then compare
> it with the expected configuration below.

**Expected configuration:**

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|----------------------------------|--------|
| First level | `“` (U+201C), with `—` (U+2014) as an alternate opening mark | *none* | `”` (U+201D), with no closing mark as the alternate |
| Second level | `‘` (U+2018) | *none* | `’` (U+2019) |
| Third level | `“` (U+201C) | *none* | `”` (U+201D) |

On the Quote marks tab, the First level Opening cell shows both marks as `“|—`: the main mark
first, then the alternate. The First level Closing cell shows `”|`: a closing `”`, or nothing,
so the check accepts an em-dash quote that ends at the end of its paragraph without a closing mark.

To enter both marks in the First level Opening cell:

1. Choose `“` from the cell's drop-down list.
2. Type a vertical line `|` straight after it.
3. Type `2014`, then press **Alt+X** to turn it into the em dash `—`.

In the First level Closing cell, leave `”` in place and type a vertical line `|` straight after
it, with nothing after the line.

The vertical line separates the main mark from the alternate. The em dash is in the cell's
drop-down list too, but you can choose only one item from the list, so it can place only one
character in a cell. When a cell holds two marks separated by `|`, the second mark cannot be
placed from the drop-down and has to be typed.

**What changes from the defaults:** fewer cells than in Scenarios A and B.

- First level Opening: keeps `“` and gains `—` as an alternate (`“` → `“|—`).
- First level Closing: keeps `”` and gains "nothing" as an alternate (`”` → `”|`).
- All three continuers: clear them from `“`, `‘` and `“` to *none*.
- **Continuer required at**: empty it.

Everything else already matches: the Second level `‘ ’` and the Third level
`“ ”`. The one mark the defaults lack is the em dash, and that is enough for the 202 results.
Matching cells are not a reason to skip them: check every cell against the conventions table
rather than assume it is right.

Continuer required at: empty. As with Menda, Waku has no continuer at any level, so the list
has nothing to require. Do it in the same order: set all three continuers to *none* first, then
clear the list. Paratext won't accept an empty list while any continuer is still set.

![The Quote marks tab for the Waku project. First level: Opening “|—, Quote Continuer *none*, Closing ”| (a closing ” or nothing). Second level: Opening ‘, Quote Continuer *none*, Closing ’. Third level: Opening “, Quote Continuer *none*, Closing ”. The Continuer required at field is empty.](assets/ss-05-waku-quote-marks.png)

**Check your work:**

- Before you run anything, press **Alt+X** in each cell you changed to confirm the character (press **Alt+X** again to switch it back). In the First level Opening cell, confirm that both marks are there: `“` (201C) and `—` (2014). An en dash `–` (U+2013) or a hyphen looks very like an em dash.
- Run the Quotations check on all books. The expected configuration gives exactly **one result**: `MRK 2:11`, "Opening quote mark found without matching closing quote mark: —". If you see more than that, compare your Quote marks tab with the expected configuration before you go any further.

![The Quotations check results panel for Waku across all books, showing a single result: MRK 2:11, Opening quote mark found without matching closing quote mark: —. Mark 2:11 is open in the text pane alongside.](assets/ss-05-waku-mrk-2-11.png)

- Classify the result, starting with what you can see for yourself. Your configuration matches
  Waku's conventions, and a single result in one verse points to the text rather than the
  settings. In the text, the em-dash speech at 2:11 has no closing mark. That alone is normal in
  Waku, because an em-dash quote may end at the end of its paragraph. But verse 12 has a second
  em dash, and it comes before any new paragraph marker. So the first speech is still open when
  the second one starts. You can see all of this from the tool and the markers, without reading
  Waku.
- List the possible explanations. There are three: a paragraph break is missing between the two
  speeches; a closing `”` is missing from the first speech; or one of the em dashes shouldn't be
  there. Any of the three would explain what you see, and you can't tell which it is in a language you
  don't read.
- Take the three explanations to the translation team and let them choose. In this practice
  project, the team's answer is that both em dashes belong in the text and that a new paragraph
  starts at verse 12. So the result is a **real error** in the text: a missing paragraph break.
- Don't change the configuration to make the result go away, and don't delete either em dash.
  Removing `—` from the First level Opening cell would clear the result, and so would deleting
  a dash. Both are wrong: `—` is an opening mark in Waku's conventions, and the team has
  confirmed that both dashes belong in the text and that a new paragraph starts at verse 12.
- Insert a `\p` paragraph marker there: in Mark 2, click immediately before the `\v 12` verse
  marker and type `\p`.

- Run the check again: click **Rerun** on the results panel, or close it and run the check again from **☰ > Tools > Run basic checks...**. If Paratext asks whether to save your edits, click **Yes**, or the results won't update. The check on all books now reports **"No errors found."**

![The Results list for the Waku project, headed Waku; All Books; Checks run: Quotations, reading No errors found.](assets/ss-05-waku-no-errors.png)

- Compare this "No errors found." with the 202 results you started from. The flood at the defaults was about the settings, not the text: without the em dash, the check couldn't recognize Waku's em-dash speeches, so it had no way to report the speech left open at Mark 2:11. The final "No errors found." means something because the configured check proved it can see Waku's marks: it found that missing paragraph break.

**✏️ Produce this (a mentor will review it).** Submit:

- a screenshot of the **Quote marks** tab for `Waku`, with the Continuer required at field visible;
- a screenshot of the results list from your final check run on all books;
- one sentence on the result the configured check reported at `MRK 2:11`, saying whether it is a real error, a configuration problem, or neither, and why.

Your mentor can't see your settings any other way, because your project stays on your computer.

## Scenario bank summary
- The same four-step workflow (inventory → rules → check → triage) applies to every language, however unusual its quotation conventions.
- Every project starts from Paratext's defaults, and the defaults can mislead in either direction: 264 results for Velna, 202 for Waku, "No errors found" for Menda. Correct every cell to the conventions, including the ones that must become *none*, before you trust any result.
- Always verify entered characters with **Alt+X** in each cell (then **Alt+X** again to switch it back) — on unfamiliar languages it is easy to confuse visually similar characters, and neither the cell nor the Example section at the bottom of the Quote marks tab can tell them apart, because both show only shapes. Use the Example section to check that the marks sit together in the right order.
- A level can have more than one opening mark: Waku's First level opens with `“` or, as an alternate, `—`, and its Opening cell shows `“|—`. A closing mark can be optional the same way: `”|` means `”` or nothing.
- Once the configuration is right, read what is left. Some results survive a correct configuration, like Velna's apostrophes, and you verify and document them. Others point to a real error in the text, like the result at Waku's Mark 2:11. You can see from the markers that one speech is still open when the next begins, but the translation team says which explanation is right. Here it is a missing paragraph break at verse 12, and you insert the `\p` there. Only after that does "No errors found." mean the text is clean.

## Scenario check-your-understanding

1. You enter Second level Opening as `‹` and Second level Closing as `›` for the Menda project, then run the check and find that every Second level opening mark generates a result. The Example section in the Quote marks tab shows the marks in reversed order from what you expect. What went wrong, and what is the fix?
2. Before you configured Menda, the Quotations check on all books reported "No errors found", although Menda's text is full of dialogue. A team lead reads that and says the quotation marks must be fine. What do you tell them, and what would make a "No errors found" on Menda worth trusting?
3. You configure Waku to its conventions and run the Quotations check on all books. It reports one result: `MRK 2:11`, "Opening quote mark found without matching closing quote mark: —". What kind of result is this, what do you do about it, and how do you know you're finished? Why can you trust your final "No errors found." when the 202 results at the defaults told you nothing about the text?

**Answers**

1. The characters were entered in the wrong fields — the left-pointing guillemet (`‹`, U+2039) is in the Opening field when it should be in the Closing field, and vice versa. Swap them: Opening should be `›` (right-pointing, U+203A), Closing should be `‹` (left-pointing, U+2039). Confirm by checking the Example section — the correct order shows `›` as the inner opening and `‹` as the inner closing.
2. It isn't evidence that the marks are fine. None of Menda's quote marks are in Paratext's default grid, so the check recognized no quote marks at all: it was reporting silence, not correctness (Lesson 1). It becomes worth trusting once the Quote marks tab matches Menda's conventions, so the check can see Menda's marks, and a fresh run reports "No errors found" again. The check on John, with its nested speech and the Third level at 19:21, is a good test that it really is reading them.
3. The configuration matches the conventions and this is a single result in one verse, so it points to the text rather than the settings. An em-dash quote may end at the end of its paragraph with no closing mark. The speech at 2:11 has none, and before its paragraph ends, verse 12 has a second em dash that opens another speech, so Paratext finds the first speech still open. That much you can see from the tool and the markers. What you can't tell, in a language you don't read, is the cause: a missing paragraph break, a missing closing `”`, or an em dash that shouldn't be there. Take those three explanations to the translation team. In the practice project, the team's answer is that both em dashes belong in the text and a new paragraph starts at verse 12, so it is a **real error** in the text: a missing paragraph break. Don't remove `—` from the First level Opening cell, and don't delete either dash. Either would make the result disappear, and both are wrong: `—` is an opening mark in Waku's conventions, and the team has confirmed the dashes. Insert a `\p` paragraph marker where the team says: in the practice project, by typing `\p` immediately before the `\v 12` verse marker. Then run the check again (**Rerun** on the results panel works; if Paratext asks whether to save your edits, click **Yes**). You're finished when the check on all books reports "No errors found." You can trust that message because the configured check has shown it recognizes Waku's marks: it found the missing break. The 202 results at the defaults came from the settings: without the em dash in the First level Opening cell, the check couldn't recognize Waku's em-dash speeches, so every `‘` inside one looked like a Second level mark with no First level around it, and the open speech at Mark 2:11 couldn't be reported at all.

---

## Where to Go from Here

### How the Quotation check fits in the Paratext checking workflow

The Quotation check is one of the **Basic Checks** in Paratext 9.5 (run via **☰ > Tools > Run basic checks...**). Basic Checks are typically run and cleared before a book moves to Consultant Check (CC). A consultant reviewer will re-run the checks during review, so the goal is a configuration that genuinely models the language — not a result list emptied by erasing correct text.

The recommended sequence for a book heading toward CC:

1. Run all Basic Checks (Quotations, Characters, Markers, Footnotes, and others).
2. Clear each check to zero actionable results by fixing text errors and refining the configuration, verifying that every remaining result is a known false positive or has been raised with the translation team.
3. Where a residual result cannot be cleared by configuration (see Scenario A), document it with a Project Note so the consultant can verify it quickly.

The Quotation check does not need to be perfect before work continues, but it must be clean before CC begins.

### Maintaining the configuration over time

Quotation Rules are set once per project and persist across sessions, but they need attention when:

- **New text is added.** Re-run the check after each significant drafting session; new text may introduce new errors.
- **A new translator joins.** Check whether they are typing the same quote-mark characters as the rest of the team. Open the **Punctuation inventory**, read each quote mark's Unicode value in the upper pane's Unicode column, and select a mark to see the verses where it occurs in the lower pane; a look-alike, such as a straight `"` (U+0022) where the conventions use `“` (U+201C), shows up as a separate entry. If you find one, raise it with the team; a find-and-replace on the new chapters may be what they decide to do.
- **A new book is started.** Some books (like Psalms, Proverbs, or Revelation) have different poetry/prose ratios. Re-run the check after completing the first draft to confirm that poetry lines (`\q`, `\q2`) are not generating false quotation results.

### Copying Quotation Rules to another project

If your language has more than one translation project (for example, a study Bible alongside the main translation), you do not need to reconfigure the Quote marks tab from scratch. Paratext 9.5 can copy settings from a base project:

Open **☰ > Project settings > Quotation Rules** on the destination project. At the bottom of the dialog, click **Copy quote mark settings...** and select the already-configured project as the source. It copies the whole Quote marks tab, **Continuer required at** list included. Check the grid cells and the list themselves after copying, not the **Example** box: it may still show the old project's marks. Review every field after copying — differences in verse structure or text conventions between the two projects may require adjustments.

### What a well-configured project looks like

A project with correctly configured Quotation Rules will:

- Return no results in narrative passages with no speech, except where the text uses a quote-mark character for another purpose as well (as Velna's text uses `’` inside words); those are the results covered by the next point.
- Have every result on an apostrophe or possessive verified as a genuine apostrophe and documented as a known false positive, or raised with the translation team (where `’` is also a quote mark, no setting removes these).
- Flag only genuine mismatches — missing marks, extra marks, wrong-level marks — in speech sections.
- Have any residual results (where the same character serves two linguistic purposes and configuration cannot distinguish them) documented in Project Notes (☰ > Insert > Project note...) so a consultant reviewer can verify them without asking for clarification.

Reaching that state is what this course has prepared you to do.

---

Previous: [Lesson 4 — Interpreting and Clearing the Check](04-interpreting-and-clearing-the-check.md) · Assessment: [Quiz](07-quiz.md)
