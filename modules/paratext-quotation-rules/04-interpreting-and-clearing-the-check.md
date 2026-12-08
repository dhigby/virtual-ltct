# Lesson 4 — Interpreting and Clearing the Check

**Estimated time:** 75 minutes

> This lesson uses `TAMBAB`, the **Phase B** copy of the Tamba New Testament practice project
> (configured, with five seeded errors). Your mentor gives you access to it before this lesson:
> receive it with **Paratext > Send/Receive projects...**, and do all of Lesson 4 in `TAMBAB`,
> not in `TAMBA`, which keeps your own Lesson 2–3 settings. See the
> [mentor guide](06-mentor-guide.md) for how the facilitator stages Phase B.
>
> **NOTE:** If `TAMBAB` isn't in your Send/Receive list, your mentor hasn't added you to it
> yet. Contact your mentor before going on; don't skip ahead or use another project.
>
> **WARNING:** Receive `TAMBAB` once. After that, never Send/Receive it: your fixes would go to
> every other learner. Save your work instead; the check runs on your own copy. If Paratext
> offers to Send/Receive (for example, after a permission change), cancel it.

**Purpose:** A configured check still produces results — and on a real project the whole value
of your work is being able to look at each one and decide, correctly and quickly, whether to
fix the *text* or fix the *settings*. This lesson is where configuration becomes
troubleshooting: reading results, classifying them, and clearing a book to zero without
erasing correct Scripture.

## Learning objectives

By the end of this lesson you will be able to:

- Classify a check result as a real error or a configuration problem.
- Take the correct corrective action for each type.
- Recognize the rare case where a result is neither — a genuine collision Paratext cannot
  resolve through configuration — and know what to do with it instead.
- Work through a result set systematically to reach zero actionable errors.

## Connect

By now you have configured `TAMBA` yourself (Lessons 2 and 3). For this lesson you switch to
`TAMBAB`, the same Tamba text with that configuration already entered. Run the check and you
will still see results — but now they *mean* something. The skill this lesson builds is the judgment call you
will make dozens of times on a real project: **fix the text, or fix the settings?**

**✏️ Reflection.** Think back to Lesson 1 — the five John 17 results that came from Paratext's
default settings rather than from anything wrong in the text, and the team lead who wanted to
add closing marks to clear them — and to a project you support:

- When a check lights up, what is your first instinct — start editing verses, or step back and
  ask whether the settings are right?
- What would go wrong if you "fixed" a check result by deleting a quotation mark from
  correctly translated text?
- How might you tell, at a glance, whether a batch of similar results is one settings gap or
  many separate text mistakes?

## Content

*This closes the **Translation Tools** "use and troubleshoot" loop: you configured the check,
now you interpret it. The core discipline is never editing correct text just to make a result
disappear — that corrupts the translation to quiet a tool.*

After configuration you will typically have two kinds of results:

1. **Real errors** — a mark is genuinely missing, extra, or at the wrong level. Fix these in
   the text. On a live project a real error goes back to the translation team, who decide the
   correction; it isn't yours to rewrite. In this course's practice projects you make the edit
   yourself.
2. **Configuration problems** — the check flags something that reveals a gap in your inventory
   or rules. Fix these by refining the configuration, not by editing the text.

**A rare third case:** occasionally a result is neither. When the same character is used as
both a Second (or Third) level closing mark and a word-medial apostrophe, Paratext's
Word-medial punctuation setting (Language Settings > Other Characters) — which looks built for
exactly this — does not actually suppress the resulting "closing quote found as a word medial
character" flag, as you saw in Lesson 2. There is no text fix (the apostrophe is correct) and
no configuration fix (the setting doesn't take effect once the character is already a quote
mark). The correct action is to verify the flagged instance really is a genuine apostrophe,
then leave it and move on — document it for whoever inherits the project rather than losing
time hunting for a setting that doesn't exist.

The one real fix is upstream of the check entirely: a different, unique character for the
apostrophe — Lesson 2 recommends `ʼ` (U+02BC MODIFIER LETTER APOSTROPHE), the character Unicode
itself designates for an apostrophe functioning as a letter rather than as punctuation. That
eliminates the collision outright rather than living with documented false positives. But
choosing the apostrophe character is an orthography decision, and it belongs to the translation
team and the language community, not to a Paratext setting. It can come up late — orthography
changes are sometimes made right up to typesetting — so you can raise it whenever the collision
appears, but you don't make it. Find out who approves orthography changes for the project (in
Chad, for example, it is the project's linguist), and don't make the change without that
approval. In this course's practice text, leave the apostrophe as
written.

![The TAMBAB project in Paratext 9.5, with Matthew 5:3 open in the left pane and the Quotations check results panel on the right, headed 7 Items and TAMBAB; All Books; Checks run: Quotations. The seven results are: MAT 5:3, Closing quote mark is possibly missing before verse 7:28; LUK 4:18, Closing quote mark is possibly missing before verse 20; JHN 3:10, Quote opened; see following message for error; JHN 3:16, Expected continuers are missing OR quote not closed; see preceding message; JHN 3:21, Closing quote [ ” U+201D ] found without matching opening, followed by the rest of that message; ACT 2:25, Opening quote mark found without matching closing quote mark: ‘; ROM 1:1, Closing quote [ ’ U+2019 ] found as a word medial character, followed by the rest of that message. The MAT 5:3 result is selected and outlined in red.](assets/ss-04-results-with-highlight.png)

Read each result as three parts: the **location** (book, chapter, verse), the **message** (what
the check thinks is wrong), and the **text in context** (open the verse and look). A useful
heuristic: the same message repeated across many verses usually points to a **configuration
gap**; a one-off result usually points to a **real error** in that verse.

**Key takeaways**

- Almost every result is one of two types: real error (fix the text) or configuration problem
  (fix the Quote marks tab or Quotation types tab).
- Never edit correct text to make a result disappear — fix the configuration instead.
- The one exception: a quote-mark/apostrophe character collision. Neither fix
  applies — verify it's genuine, document it, and move on.
- Work book by book — Matthew first, then expand. A full-NT result list is overwhelming; a
  single-book list is actionable.

## Challenge

The `TAMBAB` project is Tamba in **Phase B**: fully configured, but seeded with five deliberate
issues. Your job is to triage them correctly, then clear a book to zero. The triage table you
copy into your own notes, and your reasoning, are what a mentor reviews.

> **NOTE — Running the check again.** In this lesson you run the check again after every fix.
> You can click **Rerun** on the results panel, or close it and run the check again from
> **☰ > Tools > Run basic checks...** (with only **Quotations** ticked). If Paratext asks
> whether to save your edits, click **Yes**, or the results won't update.

### Exercise 4.1 — Triage a dirty result set

Run the check on all books of `TAMBAB` with only **Quotations** ticked in Run basic checks.
`TAMBAB` arrives with the Quotation types check enabled, so the dialog shows both boxes;
ticking **Quotation types** as well would add the Lesson 3 "possibly" results to the list.

This exercise is diagnosis only: don't change the text or the settings yet. You make the fixes
in Exercise 4.2.

The `TAMBAB` project has been seeded with five issues — but the check reports **seven** results,
because one issue (#3) is a single broken mark whose damage is reported back as three separate,
differently-worded results at three different verses. This is common: one broken mark in the middle of
a long quotation confuses the tracking on both sides of it, so the checker reports
the symptom in multiple places even though there is exactly one thing to fix. **Before reading
further, copy the table below into your own notes and fill in the Your prediction column for
all five rows — write 1 (Real error), 2
(Configuration problem), or 3 (Neither — cannot be resolved through configuration). For row 3,
make one prediction that covers all three linked results.** Only after you have written a
prediction for every row should you read the discovery prompts and open the verses.

| # | Location | Check message | Your prediction | Actual type |
|---|----------|--------------|----------------|------------|
| 1 | Matthew 5:3 | "Closing quote mark is possibly missing before verse 7:28" | ? | ? |
| 2 | Luke 4:18 | "Closing quote mark is possibly missing before verse 20" | ? | ? |
| 3 | John 3:10, 3:16, 3:21 — **one seed, three linked results** | 3:10: "Quote opened; see following message for error" · 3:16: "Expected continuers [“] are missing OR quote not closed; see preceding message" · 3:21: "Closing quote [ ” U+201D ] found without matching opening. Caused by a missing opening quote, a missing continuer, or incorrectly defined continuer rules" | ? | ? |
| 4 | Acts 2:25 | "Opening quote mark found without matching closing quote mark: ‘" — listed below it: 2:29 "First-level quote continuer", and 2:34 "First-level quote continuer" and "Second-level quote opened, but second-level quote already open" | ? | ? |
| 5 | Romans 1:1 | "Closing quote [ ’ U+2019 ] found as a word medial character. Sometimes caused when a closing quote is incorrectly used as an apostrophe" | ? | ? |

**✏️ Discovery prompts for each item:**

- Matthew 5:3 opens Jesus's speech, and the check traces it forward to verse 7:28 — the whole
  Sermon on the Mount, not just the Beatitudes. Open the span and find every place the First
  level speech should close: look at 5:12–13 as well as 7:27–28 (7:28 is the narrator again).
  What closing mark should be there, is it, and what does the check report when it is absent?
- Luke 4:18 contains an Isaiah citation. Does Tamba use dialogue marks for narrator scripture
  citations? If not, what should you do with a stray opening `“` before the citation? Notice the
  check doesn't call this mark "unexpected" — it just treats it as a legitimate new opening and
  complains that *its* close is missing, wherever the next real closing mark happens to fall.
  What does that tell you about how much the checker actually "knows" about your language's
  conventions?
- John 3:10, 3:16, and 3:21 are three separate results, but open the whole span in one sitting.
  Verse 3:16 begins a new `\p` paragraph inside Jesus's speech. What character should open a
  continued paragraph of First level speech in Tamba? If you see a straight `"` (U+0022) there
  instead, will the check recognize it as the continuer? Once you spot the one broken mark, ask
  yourself: does fixing only that one character, then running the check again, clear all three
  results, or just one?
- Acts 2:25–28: Peter cites Psalm 16. In 2:25 an opening phrase is followed by a `\q1` line
  that opens both First and Second level (`“ ‘`), and the Second level runs as one continuous
  span across several paragraph breaks. Tamba's Second level has no continuer, and `TAMBA`
  (Phase A) passes the check with this span unbroken — so the paragraph breaks are not the
  problem. The lines Paratext lists under this result point at later verses (2:29, 2:34); open
  them, but start from 2:25. Where should the Second level close, and is the closing mark there?
- Romans 1:1 has no dialogue. How could `’` (U+2019) inside a word cause the check to report a
  quotation problem? Remember what happened in Lesson 2, Exercise 2.3, when you added `’` to
  Word-medial punctuation. Is there a setting or a text change that would clear this result?

> **Stop here.** Write your prediction and your reasoning for every row before you read the
> answers below. The point of the exercise is the reasoning, and it is lost once you have seen
> the answers.

**Expected resolution (answer key):**

| # | Actual type | What the fix will be (made in Exercise 4.2) |
|---|-------------|--------|
| 1 | Real error | The fix, made in Exercise 4.2: add the missing `”` (U+201D) in two places: in Matthew 5:12, where Jesus's speech (opened with `“` U+201C at 5:3) closes before it reopens with `“` at the start of 5:13, and in 7:27, where the speech closes before the narrator resumes at 7:28 (7:28 has no quote marks). Both closing marks were deleted; the check reports the unclosed speech once, at its opening verse 5:3, tracing forward to 7:28. The fix adds both, then re-runs the check. |
| 2 | Real error | The fix, made in Exercise 4.2: delete the stray `“` (U+201C) before the Isaiah citation in Luke 4:18. Tamba does not mark narrator scripture citations; the mark was added by mistake. |
| 3 | Real error (one fix, three results) | Verse 3:16 begins a new `\p` paragraph inside Jesus's speech, so it should open with Tamba's First level Quote Continuer `“` (U+201C) — but a straight `"` (U+0022) sits there instead. That single wrong character is what produces all three results: the check doesn't recognize it as the continuer, so it reports the speech as "opened" at 3:10 (where it actually starts), reports the missing continuer at 3:16, and then reports the speech's closing `”` at 3:21 as orphaned, with nothing left to match against. The fix, made in Exercise 4.2: replace the `"` at the start of 3:16 with `“` (U+201C) and re-run the check; all three results — 3:10, 3:16, and 3:21 — clear together. Do not chase 3:10 or 3:21 individually; there is nothing wrong at those verses themselves. |
| 4 | Real error | The fix, made in Exercise 4.2: add the missing closing `’` (U+2019) in 2:28 that ends the Second level of Peter's Psalm 16 citation. In 2:25, after an opening phrase, a `\q1` line opens both First and Second level (`“ ‘`, U+201C U+2018); 2:28 closes only the Second level. The Second level runs as one span across several paragraph breaks; that is valid under Tamba's configuration (Second level has no continuer, and Phase A passes the check with the span unbroken), so don't add close/reopen pairs at the breaks. Only the closing mark is missing. |
| 5 | Neither — confirmed unresolvable | No fix to make, in Exercise 4.2 or later. The `’` (U+2019) in Romans 1:1 is a genuine apostrophe inside a word, which Paratext reads as the Second level closing mark with no matching opener. Adding `’` to ☰ > Project settings > Language Settings > Other Characters > Word-medial punctuation looks like the fix, but as you saw in Lesson 2, Exercise 2.3, it does **not** suppress this result — the check keeps flagging it even after the setting is saved and a fully fresh check is run. There is no text change to make either (the apostrophe is correct as written). Verify the character really is a word-medial apostrophe, then leave the result and move on; note it for anyone else who picks up this project so they don't re-attempt the same fix. |

### Exercise 4.2 — Reach zero *actionable* errors

**Goal:** Work through the full result list for the `TAMBAB` project until every result has
either been cleared (by fixing the text or adjusting the configuration) or, for the one
confirmed unresolvable case, verified and documented as an expected false positive. "Zero
actionable errors" does not mean a literal zero-length results list once Romans is in scope —
it means nothing left in the list still needs your action.

**Step 1** — Clear Matthew.

1. Limit the scope to Matthew.
2. Work through the results from top to bottom.
3. For each result, open the verse, decide which kind of result it is (see the table below),
   and take the action for that kind.
4. After fixing a batch, close the results panel and run the check again from Run basic checks.
    - The count drops.
5. Repeat until Matthew shows no results.

> **NOTE:** Matthew has no unresolvable cases, so a true zero is the right target there.

| Kind of result | What to do | What not to do |
| --- | --- | --- |
| **Real error** | Edit the verse text to fix the mark. Then close the results panel and run the check again. | — |
| **Configuration problem** | Adjust the Quote marks tab or Quotation types tab. Then close the results panel and run the check again. | Don't edit the text to make marks disappear. |
| **Neither (confirmed unresolvable):** a quote-mark/apostrophe collision, like Romans 1:1 | Verify the flagged character is genuinely a word-medial apostrophe, then leave it. | Don't keep trying configuration changes to clear it, and don't edit the text. |

> **NOTE:** You edit the text yourself here because this is a practice project. On a live
> project, a real error goes back to the translation team.

**Step 2** — Clear the rest of the New Testament.

1. Expand the scope one book at a time through the NT.
2. Clear each book the same way as Matthew.
3. When you reach Romans, stop at 1 result.
    - The count stops at 1 (the 1:1 apostrophe) rather than 0. That remaining result is
      correct, not a sign something is still wrong.

> **TIP — Real error or configuration problem?** Look at how often the same message appears.
> The same message repeated across many verses usually points to a configuration gap. A one-off
> result usually points to a real error in that verse.

> **TIP — Watch for linked results.** A cluster of *different* messages at nearby verses usually
> traces back to one broken mark in the middle of the chain, not three separate errors.
> Typically it is:
>
> - an "opened"/"quote opened" message, followed by
> - an "expected continuer" or "not closed" message, followed by
> - an orphaned "closing mark found without matching opening" further on.
>
> Fix the one mark, close the results panel and run the check again. Confirm the whole cluster
> clears together before treating any of the other verses in the cluster as needing their own
> fix.

**Completion criteria:**

- The Quotations check, run with only **Quotations** ticked, shows 0 results for every book
  except Romans.
- Romans shows exactly 1 result (the 1:1 apostrophe), verified as a genuine word-medial
  apostrophe and documented rather than chased with further configuration changes.

![The TAMBAB project in Paratext 9.5 after the four real errors are fixed, with Romans 1 open in the left pane. The Quotations check results panel on the right, headed 1 Item and TAMBAB; All Books; Checks run: Quotations, lists a single result: ROM 1:1, Closing quote [ ’ U+2019 ] found as a word medial character. Sometimes caused when a closing quote is incorrectly used as an apostrophe.](assets/ss-04-final-results.png)

**✏️ Produce this (a mentor will review it).** Submit the triage table from your notes
(predictions + actual types) and a one-line note for each result on the action you took and why. The point a
mentor is checking is your *reasoning* — that you fixed text only for real errors and settings
only for configuration problems.

## Change

**Self-assessment — can you explain it to a colleague?**

1. Two results appear in Luke 22: "Quote opened; see following message for error" at 22:35, and
   "Expected continuers [“] are missing OR quote not closed; see preceding message" at 22:36.
   Jesus is speaking from verse 35 through verse 38, where the speech closes with the final `”`.
   What type of result is this, and what should you do?
2. You have cleared all real errors in Matthew but 6 results remain. The translation team has
   looked at those verses and confirmed the text is as they intend it. What should you do next?
3. In Romans 8:1, a verse with no dialogue, the check reports "Second-level quote mark found
   without a preceding first-level quote: ‘". What is the most likely cause and correct action?

**You should be able to say:**

1. This is the same linked pattern as John 3:10 and 3:16 in Exercise 4.1: an "opened" message
   pointing to a following one. Open 22:35–38 in one sitting. If 22:36 begins a new paragraph
   inside the speech, Tamba's First level Quote Continuer `“` should open it. If it is missing,
   or a look-alike such as a straight `"` sits there instead, that one mark is a **real error**:
   put in the `“` (U+201C), close the results panel, run the check again, and both results
   should clear together. (On a live project the correction goes back to the translation team.)
2. Once the team has confirmed the text, the remaining results are about the settings, not the
   text — review each to find the missing rule or setting (e.g. a **Continuer required at** list
   that is missing a paragraph marker the text continues at), adjust, and re-run until they
   clear. If any
   of them is the apostrophe collision from Lesson 2, that is the third case: verify it and
   document it.
3. Most likely a stray opening `‘` with no First level speech around it, perhaps copied from a
   source text. This is not the Romans 1:1 case: that message was about `’` inside a word, and
   this one is about an opening `‘`. Open the verse and find the mark. A stray mark is a real
   error — a text correction, not a configuration change — so confirm with the translation team
   that it doesn't belong, then remove it.

**✏️ Take it to your context.** Recall a real check result you (or a translator you support)
have seen. Would you now classify it as a real error or a configuration problem — and what
would you have done differently knowing the two-type distinction?

**Next step.** You have taken one language, Tamba, from Paratext's default settings to zero
actionable errors. The [scenario bank](05-scenario-bank.md) puts the full workflow — inventory
→ rules → check → triage — to work on three unfamiliar languages (Velna, Menda, Waku), each
with its own conventions and edge cases.

---

Previous: [Lesson 3 — Configuring Quotation Types](03-configuring-quotation-types.md) · Next: [Scenario Bank — Language Scenario Practice](05-scenario-bank.md)
