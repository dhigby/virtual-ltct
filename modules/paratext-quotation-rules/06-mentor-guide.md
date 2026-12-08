# Mentor Guide — Facilitator Notes

> Facilitator-facing. Read this completely before the first session. It describes how to
> create and distribute the practice projects, how to stage the Tamba project (`TAMBA`, then
> `TAMBAB`) for each phase of the course, and what text content is required. The learner-facing lessons are
> [`01`](01-what-the-quotation-check-does.md)–[`05`](05-scenario-bank.md); the graded
> assessment is the [quiz](07-quiz.md).

## Overview

This course teaches configuration of Paratext 9.5's Quotation check using five practice
projects (`TAMBA`, `RUNDA`, `VELNA`, `MENDA`, `Waku`), plus `TAMBAB`, Tamba's Phase B copy.
Learners never touch a live translation project.

The practice projects use **real languages, adapted for the course**. Each project holds real
Scripture text and keeps its real language setting in Paratext, but carries a course name, and
its quotation marks follow conventions defined by this course. The conventions tables in the
lessons are the course's conventions, not a claim about how that language community writes, so
don't present them to learners as facts about the language. Paratext's project lists show the
real language names:

| Course project | Language setting in Paratext |
|---|---|
| `TAMBA`, `TAMBAB` | Notsi (`ncf`) |
| `RUNDA` | English (`en-US`) |
| `VELNA` | Sursurunga (`sgz`) |
| `MENDA` | English (`en-US`) |
| `Waku` | Nalik (`nal`) |

**Starting state: Paratext's defaults, not blank.** `TAMBA`, `RUNDA`, `VELNA`, `MENDA` and
`Waku` all start with Paratext 9.5's default Quotation Rules, which is what a brand-new project
gets (verified: a project created in Paratext 9.5.110 saves these defaults on creation):

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|----------------------------------|---------|
| First level | `“` | `“` | `”` |
| Second level | `‘` | `‘` | `’` |
| Third level | `“` | `“` | `”` |

Continuer required at: `p p/q1 b/q1`. Quotation types tab: Use recommended settings, check off.
These defaults are Paratext's, not the translation team's choice, and that is the teaching
point: learners correct the defaults to each language's conventions rather than filling in an
empty grid, and learn that a clean result at the defaults proves nothing. `TAMBAB` is the
exception: it holds Tamba's configured settings and the five seeds.

The Tamba project is used in two staged versions (Phase A at the defaults as `TAMBA`, Phase B
configured and seeded as `TAMBAB`) across Lessons 1–4. `RUNDA` is a second project corrected
hands-on in Lesson 2, alongside `TAMBA`, to practice a different character set and the
apostrophe conflict. The remaining three (`VELNA`, `MENDA`, `Waku`) are corrected from the
defaults, independently, in the [scenario bank](05-scenario-bank.md) — `VELNA` deliberately reuses Runda's guillemet-and-apostrophe
convention under a new name and project, so Scenario A tests the same skill on a project the
learner has not already configured.

---

## Project Setup: `TAMBA`

### Step 1 — Create the project in Paratext 9.5

1. In Paratext, open the main **Paratext** menu (☰ at the top-left of the application window) and click **New project...**
2. Set the following fields:

   | Field | Value |
   |-------|-------|
   | Full name | Tamba New Testament |
   | Short name | TAMBA |
   | Primary language | The real language whose text the project uses: Notsi (`ncf`) for Tamba. Don't create a private-use language code (see Overview). |
   | Versification | Original (or GNT if Original is unavailable) |
   | Project type | Standard |

3. Click **OK**. Paratext creates an empty project.
4. Leave all quotation settings at Paratext's defaults (see Overview) — learners correct them in Lessons 2–3.

### Step 2 — Add the minimum required text

The project must contain text in at least the following passages. All other books and chapters can be empty or contain placeholder text.

| Book | Passage | Required because |
|------|---------|------------------|
| Matthew | 5:1–7:29 (the Sermon on the Mount) | Exercise 4.1 seed #1 — multi-paragraph speech. Jesus's First level speech opens with `“` at 5:3, closes with `”` in 5:12, reopens with `“` at the start of 5:13 and closes again with `”` in 7:27; 7:28 (narration) has no quote marks. The whole sermon must be built and correctly continuer-marked through chapter 7, since the check traces the seeded unclosed quote to 7:28 |
| Matthew | 26:1–75 (arrest and trial) | Lesson 3 check verification — heavy dialogue |
| Luke | 4:14–21 | Exercise 4.1 seed #2 — Isaiah citation |
| John | 3:10–21 | Exercise 4.1 seed #3 — First level continuer at the start of 3:16 (its three linked results fall at 3:10, 3:16 and 3:21) |
| John | 17 | Exercise 1.1 — at the defaults the check reports five results here (17:1, 17:6, 17:13, 17:20, 17:24), which clear once `pi` is in the Continuer required at list (Exercise 2.1) |
| Acts | 2:22–28 (Peter's Pentecost speech) | Exercise 4.1 seed #4 — Psalm 16 citation |
| Romans | 1:1–7 | Exercise 4.1 seed #5 — apostrophe-conflict scenario |

For all other books, inserting one or two placeholder verses is sufficient. At Paratext's defaults, Exercise 1.1 (all books) gives exactly five results, all in John 17, each "Opening quote mark found without matching closing quote mark: “"; the lesson teaches that these come from the defaults, not from errors in the text. Adding `pi` to the default list clears all five (adding only `pi/pi` leaves 17:1 and 17:6). The default Second and Third level continuers produce no results in Tamba's text. Five or more books with at least a few verses each is sufficient.

### Step 3 — Apply correct Tamba quotation marks throughout

All dialogue in the required passages must use the correct Tamba quotation characters:

| Level | Opening | Quote Continuer at new paragraph | Closing |
|-------|---------|-----------------------------------|----------|
| First level (primary speech) | `“` U+201C | `“` U+201C (same as opening) | `”` U+201D |
| Second level (embedded speech) | `‘` U+2018 | *none — no continuer* | `’` U+2019 |
| Third level (tertiary, rare) | `“` U+201C | *none — no continuer* | `”` U+201D |

**Apostrophes:** Phase A text should contain **no contractions or possessives** — Tamba’s course conventions do not include apostrophes in Phase A, consistent with Exercise 2.3 (which uses Runda as the apostrophe-conflict example, not Tamba). For Phase B, in the text near Romans 1:1 include a word with `’` (U+2019) as an apostrophe — the same character as Tamba’s Second level closing mark. This seeds Exercise 4.1, item 5, which Lesson 4 classifies as **Neither** — a quote-mark/apostrophe collision that neither a text fix nor a configuration change clears.

**Paragraph-spanning speech:** Matthew 5:3–7:27 (the whole Sermon on the Mount) is the key example — not just the Beatitudes. The Beatitudes (5:3–10) are `\q1` lines, each followed by a `\q2` line, with a `\b` blank line between verses. From 5:11 the sermon is in `\p` paragraphs, most holding several verses, and the Lord's Prayer (6:9–13) is `\q1`/`\q2` lines again, following a `\p`. Jesus's speech opens with `“` (U+201C) at verse 5:3. Because Tamba's First level uses a Quote Continuer, each following Beatitude, each following `\p` paragraph and the first line of the Lord's Prayer also opens with `“` (U+201C) — the same character, repeated to signal the speech continues from the previous paragraph. The speech closes with `”` (U+201D) in 5:12 and reopens with `“` at the start of 5:13, then closes again with `”` in 7:27. Verse 7:28, the narrator's aside that ends the sermon, carries no quote marks. This is what the learner configures in Exercise 2.1 (Quote marks tab — the continuer character) and Exercise 3.2 (Quotation types tab — Continued quotation = Use quote marks). Lesson 3's Exercise 3.2 ("Check your work") asks the learner to confirm that the "Quote mark found where it possibly should not occur [Continued quotation]" results in Matthew 5 (5:3 and 5:13, for example) are gone once Continued quotation = Use quote marks, so the whole span must exist correctly marked in the Phase A baseline from Lesson 3 on. Exercise 4.1 seed #1 also depends on both closing marks (in 5:12 and in 7:27) being present in Phase A, since Phase B deletes both.

**SME verification — confirmed:** a Paratext 9.5 run on a built `TAMBA` project confirmed the Quotation types "Continued quotation" setting does govern whether Paratext expects a configured continuer character at a paragraph break, independent of the Second and Third level settings (which have no continuer in Tamba). It also surfaced two behaviors the original design hadn't accounted for, both now reflected in the Lesson 4 Seeding table below and in Lesson 4's Exercise 4.1: (1) an unclosed First level quotation is reported at its opening verse with wording that traces forward to wherever the next real closing mark happens to fall, rather than a fixed nearby verse; (2) a single corrupted mark — in seed #3, the First level continuer at a paragraph break — can cascade into multiple linked results on either side of the break rather than one isolated result. Re-verify both if the seeded text is rebuilt from scratch, since exact locations depend on the specific project build.

Do **not** enter Tamba's conventions in Quotation Rules at this stage. The project should arrive at learners with Paratext's defaults, exactly as a new project saves them.

### Step 4 — Stage two versions of the project

The course requires two states of the Tamba project:

**Phase A — Lessons 1–3 (Paratext defaults)**

- Quote marks tab: Paratext's defaults (`“ “ ”` / `‘ ‘ ’` / `“ “ ”`, Continuer required at `p p/q1 b/q1`)
- Quotation types tab: Use recommended settings, check off
- Text: correct marks, no deliberate errors

Make Phase A available before learners begin Lesson 1 (Step 5). Learners correct the defaults themselves during Lessons 2–3.

**Phase B — Lesson 4 (configured + seeded errors)**

- Quote marks tab: fully configured per the Tamba settings above (Exercise 2.1 values), Continuer required at `p p/q1 b/q1 pi m/q1`
- Quotation types tab: recommended defaults with two customizations — Quotation from another source = **Quote marks are optional** and Continued quotation = **Use quote marks** (the Exercise 3.2 result). Every other type stays at its recommended setting, including Indirect = **Quote marks are optional** and Self quote = Use quote marks.

  > **NOTE:** Exercise 3.2 used to have a third change, Indirect = **Never use quote marks**. It was removed after testing on 2026-11-17 (see **Reviewing Lesson 2–3 work** in Step 5). `TAMBAB` was updated to the two-change version on 2026-12-07, with Indirect at **Quote marks are optional**, both on the server and in the Phase B backup. A copy of `TAMBAB` received before that date may still have Indirect at Never use quote marks, so check that row on any older copy. Lesson 4 runs the Quotations check only, so this setting doesn't change Lesson 4's seven results.
- Text: same as Phase A, plus the five deliberate errors from the Lesson 4 Seeding table below

Phase A and Phase B are two **separate** registered projects: `TAMBA` (Phase A) and `TAMBAB` (Phase B, full name also *Tamba New Testament*). Learners can't see `TAMBAB` until you add them to it, which you do just before Exercise 4.1 (Step 5). Keep `TAMBA` at Phase A at all times: if Phase B content ever reaches `TAMBA`, every learner who receives it for Lessons 1–3 gets the answers.

### Step 5 — Make the projects available through Send/Receive

Learners use Paratext **Send/Receive** only to get the projects. Each learner receives each project once, then works in their own copy on their own computer and never sends. Because nobody sends, the server copy stays at its starting state: any number of learners can work at the same time without overwriting each other, and there is nothing to reset between learners.

All six projects (`TAMBA`, `TAMBAB`, `RUNDA`, `VELNA`, `MENDA`, `Waku`) are already on the Send/Receive server at their starting state, each with its `## Course starting state (defaults)` point marked in project history. Your job as mentor is to add each learner as a user (see **For each learner** below). You don't set the projects up yourself. The only use for a backup file is a learner who can't use Send/Receive (see **When Send/Receive isn't an option** below).

**The backup set.** These are prebuilt and verified. Kevin keeps the master set, outside the course repository — never in the course folder, because everything in a course folder is published on the review sites. The Phase B backup contains the Lesson 2–3 answers and the configured state of every seed, so it must stay where only mentors can reach it. When a learner needs a backup, ask Kevin for the specific file.

"Paratext defaults" below means the default Quotation Rules in the Overview table: `“ “ ”` / `‘ ‘ ’` / `“ “ ”`, Continuer required at `p p/q1 b/q1`, Quotation types on Use recommended settings with the check off.

Use this table to know which file to ask for and give an offline learner, for the project and lesson they've reached:

| Backup file | Project | State it restores | Needed for |
|---|---|---|---|
| `Tamba New Testament 2026-12-07.zip` | `TAMBA` | **Phase A**: Paratext defaults, clean text | Lessons 1–3 |
| `TAMBAB Phase B 2026-12-07.zip` | `TAMBAB` | **Phase B**: Lesson 2–3 settings entered, Quotation types check on, the five seeds in the text | Lesson 4 |
| `Runda New Testament 2026-10-13.zip` | `RUNDA` | Paratext defaults | Lesson 2 |
| `Velna New Testament 2026-10-12.zip` | `VELNA` | Paratext defaults (Word-medial punctuation empty) | Scenario A |
| `Menda New Testament 2026-10-12.zip` | `MENDA` | Paratext defaults | Scenario B |
| `Waku New Testament 2026-11-17.zip` | `Waku` | Paratext defaults | Scenario C |

The Phase A and Phase B projects both have the full name *Tamba New Testament*, so Paratext's default backup names for them differ only by date. Keep the Phase B file named `TAMBAB Phase B …`, so it can't be mistaken for the Phase A backup. Giving the Phase B file to a learner in Lessons 1–3 gives them the answers.

Each backup already carries the project's Paratext Registry registration (visibility: Test), so restoring one does not create a new project on the Registry, as long as the learner doesn't register the restored copy (see *When Send/Receive isn't an option* below).

**Nothing to restore in your own Paratext.** The projects are already set up on the server and marked, so a mentor doesn't restore any backup. Don't restore a backup over a project you already have, and never Send/Receive a restored backup: it would push over the shared project that every learner receives.

**For each learner, in your own Paratext**

You add the learner by the user name their copy of Paratext is registered under (**Help > Registration information...**). Get that name from them before you set them up.

1. Add the learner to each project they need now. In the project's window, open **☰ > Project settings > User permissions...**, then:
   1. Click **Add User...** and add the learner.
   2. Click **Change Role...** next to the learner's name and choose **Administrator**.
   3. Click **Book Permissions...** and give them **all books**. A new user starts with *Editable Books: None*, even as an Administrator, so don't skip this step. Do it before the learner receives the project.
   4. Click **OK**.

   The learner needs Administrator because Lesson 3 and the scenarios have them tick *Enable the Quotation types check*, and Lesson 2 has them change Language Settings. Those are administrator-only settings.
2. Send the changes to the server: **☰ > Send/Receive this project**. This is how the learner's access reaches the server.

![The User permissions dialog for a practice project, listing two users with the Administrator role. One shows Editable Books: None and the other All books in project. Numbered callouts mark the order of use: 1 Add User... at the bottom left, 2 the Change Role... link at the top right, 3 Book Permissions... and 4 OK.](assets/ss-06-user-permissions.png)

**The learner receives a project** from the main Paratext menu (top left of the Paratext window, not a project window's ☰ menu):

1. **Paratext > Send/Receive projects...**
2. Under **Send/Receive With**, leave **Internet server** selected.
3. The list shows every project the learner has been given access to. A project they don't have on their computer yet is counted under the **New** button above the list. Tick the course project(s) they need now, and click **Send/Receive**. Paratext downloads them.

> **WARNING:** Tell the learner: receive each project once. After that, never Send/Receive it, because their changes would go to every other learner. They save their work instead. The check runs on their own copy, so their work counts without sending it. If Paratext offers to Send/Receive (for example, after a permission change), they cancel it. In testing, when Book Permissions were granted, Paratext offered a Send/Receive; cancelling it was fine and the permission still worked locally.

![The Send/Receive Projects dialog with Internet server selected under Send/Receive With. The project list shows the five course projects, MENDA, RUNDA, TAMBA, VELNA and Waku, each ticked, with its full name, last Send/Receive time and language. Above the list, filter buttons read All, None, Edited 2 and New 8.](assets/ss-06-send-receive-projects.png)

**When to make each project available**

| Before… | Project | Mentor | Learner |
|---|---|---|---|
| Lesson 1 | `TAMBA` (Phase A) | Add the learner (as above), then Send/Receive `TAMBA` | Receives `TAMBA` once |
| Lesson 2 | `RUNDA` | Add the learner (as above), then Send/Receive `RUNDA` | Receives `RUNDA` once |
| Lesson 4 | `TAMBAB` (Phase B) | Add the learner to `TAMBAB` (User permissions, as above), then Send/Receive `TAMBAB` | Receives `TAMBAB` once, and works in it, not in `TAMBA`, for Lesson 4 |
| Scenario bank | `VELNA`, `MENDA`, `Waku` | Add the learner (as above), then Send/Receive each | Receives all three once |

`TAMBAB` arrives with the reference Lesson 2–3 configuration already entered, so Lesson 4 starts from a known-good setup whatever the learner entered in `TAMBA`.

**Reviewing Lesson 2–3 work.** Review the learner's Lesson 2–3 settings before they move on to Lesson 4: that's where their own configuration work is. Learners don't send, so you can't see their settings through Send/Receive. Instead, with each lesson's **✏️ Produce this** task they submit screenshots: the **Quote marks** tab for `TAMBA` and `RUNDA` (Lesson 2), and the **Quotation types** tab for `TAMBA` (Lesson 3). Check those against the README convention tables and the Exercise 3.2 settings table.

For `TAMBA`, a clean check is not enough evidence. At the defaults the check gives five results, all in John 17 (Lesson 1); after Exercise 2.1 it gives "No errors found". But adding only `pi` to the default list also clears all five, and the default Second and Third level continuers produce no results in Tamba's text. So look at the screenshot itself: Second and Third level continuers at *none*, and the list reading `p p/q1 b/q1 pi m/q1`. A learner who stopped when the result list emptied has missed the lesson's point.

For Lesson 3's one-sentence-per-type explanations, expect three: Quotation from another source and Continued quotation diverge from the recommended settings (items 2 and 3 of Exercise 3.2's team facts), and Self quote is checked and kept, because the recommended Use quote marks already matches item 4 (its count on `TAMBA` is 0). The task doesn't ask about Indirect, because none of the team facts covers indirect speech.

For Lesson 3, expect these counts on `TAMBA` (verified in Paratext 9.5 on 2026-11-17: all books, Quote marks tab as in Exercise 2.1, the Quotation types check enabled, and both **Quotations** and **Quotation types** ticked in Run basic checks). All of them are Quotation types results; the Quotations check itself reports nothing on configured `TAMBA`.

| Quotation types settings | Results |
|---|---|
| Use recommended settings (Exercise 3.2, Step 2) | 25: "Quote mark found where it possibly should not occur [Continued quotation]: “" (e.g. MAT 5:3, 5:13, 11:21, 13:18) and "Quote mark missing where it possibly should occur [Quotation from another source]" (e.g. MAT 9:36) |
| The two Exercise 3.2 changes (Quotation from another source = Quote marks are optional, Continued quotation = Use quote marks) | 12, listed below |

The 12 that remain:

| Message | Results | Where |
|---|---|---|
| "Quote mark missing where it possibly should occur [Normal]" | 7 | LUK 4:18-19, LUK 6:40, LUK 13:5, LUK 24:29, JHN 7:24, JHN 13:32, ACT 16:35 |
| "Quote mark found where it possibly should not occur [Hypothetical]: “" | 3 | ROM 3:8, ROM 9:19, ROM 11:19 |
| "Quote mark missing where it possibly should occur [Continued quotation]" | 1 | ROM 16:22 |
| "Quote mark found in a verse where it is not used in other texts: “" | 1 | LUK 1:41 |

The learner's submission should group these 12 by message type and frame a question for the translation team about each group. It should not fix them, and it should not call them errors or false positives: the lesson teaches that the learner can't judge them in a language they don't read. A learner who edited the text, or changed further settings, to empty the list has missed the point. A learner who reports 39 results has also set Indirect to **Never use quote marks**, which adds 27 "Quote mark found where it possibly should not occur [Indirect]: “" results; send them back to the final settings table. With the check enabled, the tab shows **Self quote (0)** for `TAMBA`, which is why the lesson has the learner leave that setting alone.

**When a learner finishes the course.** The projects are shared by every learner, so the user list should hold only people currently taking the course. When a learner completes the course, or stops partway through, remove them from every course project you added them to (up to all six: `TAMBA`, `RUNDA`, `TAMBAB`, `VELNA`, `MENDA`, `Waku`). In your own Paratext:

1. In each project the learner was added to, open **☰ > Project settings > User permissions...**, click **Remove** next to their name, then **OK**.
2. Send the change to the server: **☰ > Send/Receive this project**. As with adding, this is how the change reaches the server.

Removing the learner doesn't delete the copies on their own computer. They can delete those themselves with **☰ > Project > Delete project...**

**Mark the starting state.** Quotation Rules and Language Settings apply to the whole project, and Send/Receive carries any change to everyone who receives afterwards. If a learner sends by mistake, the marked point is how you put the server copy's text back; the settings you reset by hand (see below). You can't restore a backup over the project instead: Paratext refuses to load it (*"Waku - Waku New Testament has the same ID as Waku - Waku New Testament and was not loaded."*), and Send/Receive would bring the learner's changes back from the server anyway. So the starting state is marked once, as the point to go back to.

**All six projects already carry this mark** (`TAMBA`, `TAMBAB`, `RUNDA`, `VELNA`, `MENDA`, `Waku`), with the comment `## Course starting state (defaults)`, so a mentor has nothing to do here. It is the point the **If a learner sends by mistake** steps below revert to.

**Only if a project is ever rebuilt** (for example, from scratch, as the scenario-bank setup section describes), mark it again after the rebuild, before any learner receives it:

1. In the project window, open **☰ > Project > Mark point in history...**
2. Type the comment `## Course starting state (defaults)` and click **OK**. Use the same comment on every project, `TAMBAB` included, so every project's reset point is found the same way. The newest mark is the one to revert to.
3. Send/Receive the project.

> **TIP:** Paratext adds many history entries of its own. Starting your comment with `##` makes your marked point easy to spot in the list later.

![The Project section of a project window's ☰ menu, with Mark point in history... highlighted between Send/Receive this project and Export draft PDF (PTXprint)....](assets/ss-06-mark-point-in-history.png)

![The Mark Point in Project History dialog for TAMBA, with "## Course starting state (defaults)" typed in the Comment box. The help text below reads that all changes will be saved and the current state recorded, so the project can later be compared or restored to exactly how it is now. OK and Cancel are at the bottom.](assets/ss-06-mark-point-comment.png)

**If a learner sends by mistake.** This is a recovery step, not routine: the server copy only leaves its starting state if someone sends. If a learner does Send/Receive a project after working in it, you or the learner put it back to its starting state. In that project:

> **NOTE:** Reverting puts back the text only. Paratext's help describes no way to roll back settings, so step 2 is not optional.

1. **Put back the text.** Open **☰ > Project > Project history...**, click your `## Course starting state (defaults)` entry (if there's more than one, use the newest), then click **Revert Books...**. In **Select which books to restore**, click **All Books**, then **OK**. This undoes the learner's text edits (Lesson 4 fixes, scenario edits).
2. **Set the Quotation Rules back by hand.** Open **☰ > Project settings > Quotation Rules** and set it to that project's starting state:
    - **`TAMBA`, `RUNDA`, `VELNA`, `MENDA`, `Waku`:** the Paratext defaults (see the table in the Overview). Quote marks `“ “ ”` / `‘ ‘ ’` / `“ “ ”`, Continuer required at `p p/q1 b/q1`. Quotation types tab: **Use recommended settings**, with the check box off. You can use **Copy quote mark settings...** from another project still at the defaults; it brings the Continuer required at list across too. Confirm the list reads correctly afterwards, and check the cells rather than the Example box, which may still show the old marks.
    - **`TAMBAB`:** Tamba's configured settings (the README's Tamba table and the Phase B description in Step 4). Quote marks `“ “ ”` / `‘` *none* `’` / `“` *none* `”`, Continuer required at `p p/q1 b/q1 pi m/q1`. Quotation types tab: **Custom settings**, check box on, with the Exercise 3.2 settings (two changes; Indirect stays at **Quote marks are optional**). **Copy quote mark settings...** from a project at this state brings the list across with the marks; confirm the list reads correctly afterwards.
3. **Check Language Settings where the course has learners change them.** Open **☰ > Project settings > Language Settings > Other Characters** and make sure **Word-medial punctuation** is back to its starting state (empty) on `RUNDA`, where learners add `’` in Exercise 2.3. Check `VELNA` and `TAMBAB` too: the course no longer asks learners to add it there, but some will try it anyway.
4. Click **OK**, then Send/Receive the project.

> **WARNING:** Reverting has costs. It also wipes the learner's own work since the marked point, so they redo it. And anyone who received the project between the send and the revert keeps the leaked settings.

**If a learner received the leaked settings**, reverting the server copy doesn't fix their copy. After the revert, tell them to:

1. Delete their copy: **☰ > Project > Delete project...**
2. Receive it again: **Paratext > Send/Receive projects...**
3. Redo their own work in that project.

Deleting their copy doesn't remove them from the project, so it appears in their Send/Receive list again straight away.

Reverting doesn't remove users. That doesn't matter here, because the learner keeps working; if you also want to take them off the project, remove them yourself as in **When a learner finishes the course** above.

![The Project section of the ☰ menu with Project history... highlighted, among Project health report..., Manage books, Delete project..., Recent changes... and Mark point in history....](assets/ss-06-project-history-menu.png)

![The Project History window for TAMBA, titled Project History (13 Versions). The toolbar holds the All versions and All books filters, a Search project history box and, at its right end, the Revert Books... button. The selected entry, outlined, is dated 2026-10-12 by Kevin Nicholas and reads "## Course starting state (defaults)". Above it is a later 2026-10-13 entry by Kevin Nicholas; below it are older entries, including Jenni Beadle's 2026-10-10 "## Course starting state. 2026".](assets/ss-06-project-history-revert-books-tool.png)

![The Select which books to restore dialog. Buttons on the left read All Books, Old Testament, New Testament, Deuterocanon, Extra material and Deselect All; the list on the right shows Matthew, Luke, John, Acts and Romans.](assets/ss-06-project-history-revert-books-select-books.png)

**When Send/Receive isn't an option.** If a learner has no reliable internet connection, give them the matching backup file to restore on their own computer instead (**Paratext menu > Advanced > Restore project from file...**). Ask Kevin for the specific file (see the backup table in Step 5). Give each project's backup only when the learner reaches the lesson that uses it, as in the README's Before…/Receive table: `TAMBA` before Lesson 1, `RUNDA` before Lesson 2, `TAMBAB` before Lesson 4, and `VELNA`, `MENDA` and `Waku` before the scenario bank. Never hand out the `TAMBAB` backup before Lesson 4 in particular: it holds the answers to Lessons 2 and 3.

**What an offline learner sees.** The restored project opens and can be edited: the learner can save Quotation Rules and run the checks, so the course works. Paratext treats it as a new, unregistered copy, and shows a banner: "For full Paratext functionality, please register project via Project properties...". Tell the learner to close the banner and **not** register the project, because registering creates a new project on the Paratext Registry. The copy can't be sent anywhere: Send/Receive lists no projects shared with them. (Checked in Paratext 9.5 on 2026-12-04, restoring the `MENDA` backup as a user who isn't a member.)

---

## Project Setup: `RUNDA` (Lesson 2)

`RUNDA` is a second practice project, alongside `TAMBA`, used hands-on in Lesson 2
(Exercises 2.2–2.3) to practice correcting the defaults to a different character set (guillemets) and to work through the
word-medial apostrophe conflict — including discovering, on a real Paratext 9.5 check, that
Word-medial punctuation does not actually clear the resulting flag. It must be installed before
learners start Lesson 2, not just before the scenario bank.

| Field | Value |
|-------|-------|
| Quotation style | Guillemet outer (`«` / `»`), curly single inner (`‘` / `’`) |
| Minimum books suggested | Matthew, Luke, John (dialogue-heavy) |

Include words using `’` (U+2019) as an apostrophe somewhere in the text, so Exercise 2.3's
word-medial punctuation conflict has real examples to work through — the exercise now expects
learners to confirm the check keeps flagging these even after configuring Word-medial
punctuation, not to reach zero results. Leave Quotation Rules at Paratext's defaults — learners
correct them during Lesson 2. `RUNDA` is already on the Send/Receive server at this starting
state; add the learner as described in Step 5 above. A prebuilt backup is available from Kevin,
for a learner who can't use Send/Receive.

**Expected results (Quotations check):**

| State | All books | Matthew | What the learner should notice |
|---|---|---|---|
| Paratext defaults (start of Exercise 2.2) | 1110 | — | Mostly (767 of the 1110) "Closing quote [ ’ U+2019 ] found as a word medial character…": the text uses `’` as an apostrophe (in contractions and possessives) as well as the Second level closing mark. Plus "Second-level quote mark found without a preceding first-level quote: ‘" (e.g. Matthew 2:6, 4:4, 4:6) and "Closing quote [ ’ U+2019 ] found without matching opening…" (Matthew 5:10). Guillemets aren't in the defaults. |
| Exercise 2.2 settings (First level `« « »`, Second level `‘` *none* `’`, Third level *none*, list `p`) | 847 | 252 | The Second-level-without-first results are gone. Almost all that remains is the word-medial `’` (Exercise 2.3's subject), plus the 5:3 "Opening quote mark found without matching closing quote mark: «". |

The point to listen for when you review: 1110 → 847 looks like little progress, but almost all of
the 847 are one apostrophe clash. The learner should be reading the messages, not the count.

---

## Project Setup: `VELNA`, `MENDA`, and `Waku` (Scenario bank)

Each scenario-bank project needs enough text to produce meaningful check results, but no deliberate errors need to be seeded, apart from the missing paragraph break `Waku` must keep at Mark 2:11–12 (see the table) — learners correct these projects from Paratext's defaults, independently, having never seen them before.

| Project | Quotation style | Minimum books suggested |
|---------|----------------|-------------------------|
| `VELNA` | Guillemet outer (`«` / `»`), curly single inner (`‘` / `’`) — Guillemet style (Scenario A). Include words with `’` (U+2019) as apostrophes so learners encounter the apostrophe conflict. | Matthew, Luke, John (dialogue-heavy) |
| `MENDA` | Double guillemets outer, reversed single guillemets inner: `«...›...‹...»`; Third level returns to `«...»` — include at least one third-level quote (John 19:21) (Scenario B) | John (dialogue-heavy, contains the 19:21 third-level example) |
| `Waku` | First level opens with `“` (U+201C) or, as an alternate, `—` (U+2014), and closes with `”` (U+201D), though an em-dash quote may have no closing mark and end at the end of its paragraph; Second level `‘...’`; Third level `“...”` (the same marks as First level, which is allowed because Third level never sits directly inside First); no continuers at any level (Scenario C) | Matthew, Mark, Luke, John, Acts (stretch exercise). Mark 2:11–12 carries the missing paragraph break the scenario depends on: the em-dash speech at 2:11 has no closing mark, and verse 12, which holds a second em-dash speech, stays in the 2:11 paragraph. It is the one real error learners find, and they fix it by typing `\p` immediately before `\v 12`. Keep that break missing when you rebuild the project. |

Apply the correct quotation characters for each language throughout the text. Leave Quotation Rules at Paratext's defaults — learners correct them as part of the scenario.

**Expected results at the defaults, and after correction (Quotations check, all books):**

| Project | At Paratext's defaults | After the scenario's configuration | Note for review |
|---|---|---|---|
| `VELNA` | 264 — mostly "Second-level quote mark found without a preceding first-level quote: ‘", plus word-medial `’` (e.g. Matthew 1:1) | 3: word-medial `’` at Matthew 1:1, Luke 1:1 and John 1:1 | The `’` results remain after correction (expected; see Scenario A). 264 → 3. Velna's text uses `’` as a glottal stop (Matthew 1:1, Luke 1:1, John 1:1; not Mark 1:1) and in contractions (e.g. Matthew 1:6, 1:20), in narrative as well as speech, so narrative passages are not result-free. Re-run with the Scenario A configuration and list `p b/q1 pi` (2026-10-22): still exactly the 3 results at the 1:1 verses; the contractions at Matthew 1:6 and 1:20 are not flagged. |
| `MENDA` | "No errors found." | "No errors found." | At the defaults this is a false clean result. Menda's text does use guillemets (confirmed in the Punctuation inventory), but none of them are in the defaults, so the check recognizes no quote marks at all. Ask the learner why that isn't good news. Because the configured run gives the same message, the result alone can't tell you the learner configured Menda: look at their Quote marks tab. |
| `Waku` | 202 — 191 "Second-level quote mark found without a preceding first-level quote: ‘" (first at Matthew 2:6) and 11 "Third-level quote mark found without a preceding second-level quote: “" (e.g. Matthew 15:5, 22:44, Mark 12:36, Luke 12:19, 15:18) | 1: `MRK 2:11` "Opening quote mark found without matching closing quote mark: —". After the learner types `\p` immediately before `\v 12` and runs the check again: "No errors found." (verified 2026-11-17) | The defaults don't contain `—`, so a speech opened with an em dash isn't recognized as First level, and every `‘` inside it looks like a Second level mark with no First level around it (and each Third level `“` inside that `‘` is reported too). The question to listen for: "where is the First level these `‘` marks belong to?" The answer is the em dash. The missing paragraph break at Mark 2:11–12 is already in the text at the defaults, but the check can't report it while it doesn't recognize `—`. MRK 2:11 is a **real error** in the text's paragraphing, not in its marks. The em-dash speech at 2:11 has no closing mark (normal in Waku: an em-dash quote may end at the end of its paragraph), but before that paragraph ends, verse 12 has a second em dash that opens another speech, so the first is still open when the second starts. Both em dashes are correct and stay. The fix is a `\p` typed immediately before `\v 12`. Removing `—` from the First level Opening cell or deleting either dash would also clear the result; both are wrong, so treat either as a misconception to address. Listen for the learner asking the translation team whether and where a new paragraph starts, rather than deciding it themselves. Unlike Menda, the final "No errors found." can't come from the defaults, but it doesn't show how the learner got there: deleting a dash at Mark 2:11–12 also clears the result. Look at their Quote marks tab and at Mark 2:11–12. The tab should show First level `“\|—` / *none* / `”`, Second level `‘` / *none* / `’`, Third level `“` / *none* / `”`, and Continuer required at empty; both em dashes should still be there, with `\p` before `\v 12`. Only the First level Opening, the three continuers and the list differ from the defaults, so a tab that looks almost untouched may still be right. |

**Reviewing scenario submissions.** Learners don't send, so each scenario's **✏️ Produce this** task is how you see their work: a screenshot of the Quote marks tab (all three scenarios), a screenshot of the Quotation types tab (Scenarios A and B only; Scenario C has no Quotation types step), a screenshot of the final results list, and one sentence per remaining result. What to look for:

- **Quote marks tab.** Check every cell and the Continuer required at field against the scenario's expected configuration, not just the result count. For `MENDA` the result can't tell you the learner configured anything, and for `Waku` a tab that looks almost untouched may still be right (see the table above).
- **Quotation types tab.** The enable box is ticked. `VELNA`: Custom settings with exactly one change, Continued quotation = Use quote marks; every other type at its recommended setting. `MENDA`: Use recommended settings, nothing changed.
- **Results list.** `VELNA`: the 3 word-medial `’` results at Matthew 1:1, Luke 1:1 and John 1:1. `MENDA`: "No errors found." `Waku`: "No errors found.", after the `\p` before `\v 12`.
- **The sentences.** `VELNA`'s three results are neither a real error nor a configuration problem: they are the apostrophe collision, verified by position (a `’` between two letters) and set aside, with no setting expected to clear them. Push back on a sentence that calls them real errors or says a setting would clear them. For `MENDA`, expect a sentence on why this "No errors found." can be trusted when the one at the defaults couldn't: the configured check can now see Menda's marks. For `Waku`, expect `MRK 2:11` classified as a real error in the paragraphing, with the three possible explanations taken to the translation team rather than chosen by the learner.
- **Reasoning from the text.** The learner can't read these languages, so a sentence that classifies a result by judging what the words say is the misconception to address. The classification should rest on position, markers, the conventions table and, where it is needed, the translation team's answer.

**Reviewing Scenario B (`MENDA`).** Menda holds only John, so a run on John and a run on all
books are the same run. Verified in Paratext 9.5:

- **Full configuration.** First level `«` *none* `»`, Second level `›` *none* `‹`, Third level
  `«` *none* `»`, with the Quotation types check enabled at Use recommended settings: "No errors
  found." The result is the same whether the Continuer required at list is `p p/q1 b/q1` or
  empty: once all three continuers are *none*, clearing the list changes nothing in the check.
  The scenario still has learners clear it, because Menda's conventions have no continuers and
  the course teaches setting what the conventions say. Check the list on their Quote marks tab.
- **The John 19:21 discovery prompt.** Menda's Third level uses `«` and `»`, the same characters
  as First level. With First and Second level correct but Third level left at the defaults
  (`“ “ ”`), the check gives exactly **4 results, all at John 19:21**, and the same 4 whether the
  Third level continuer is `“` or *none*:
  - "Opening quote mark found without matching closing quote mark: «"
  - "Opening quote mark found without matching closing quote mark: ›"
  - "Closing quote [ ‹ U+2039 ] found without matching opening. Caused by a missing opening quote, a missing continuer, or incorrectly defined continuer rules: ‹"
  - "Closing quote [ » U+00BB ] found without matching opening. Caused by a missing opening quote, a missing continuer, or incorrectly defined continuer rules: »"

  The diagnostic to listen for: results only at 19:21 mean Third level wasn't changed; results
  throughout John point to First or Second level.
- **Second level reversed** (`‹` in Opening, `›` in Closing): **160 results** throughout John,
  in pairs per verse: "Closing quote [ › U+203A ] found without matching opening. Caused by a
  missing opening quote, a missing continuer, or incorrectly defined continuer rules: ›" and
  "Opening quote mark found without matching closing quote mark: ‹". Note: with only the
  Quotations check run (Quotation types not enabled, or its box not ticked in Run basic checks)
  the count is **125**. All counts in this section assume the Quotation types check is enabled
  on the project and both **Quotations** and **Quotation types** are ticked in Run basic checks;
  the Quotation types box appears in that dialog only once the check is enabled, and its results
  are reported only when it is ticked.
- **First level reversed** (`»` in Opening, `«` in Closing): **366 results** throughout John.
  The Example box gives it away immediately: the preview opens with `»` and ends with `«` (for
  example `»A man carrying … upstairs.«`). Send the learner to the Example box first — the
  reversed order is visible before they even run the check. Confirmed in Paratext 9.5 with both
  Quotations and Quotation types checks enabled. Note: entering `«` in the Closing field and
  leaving Opening as `«` (same character both sides) does **not** produce errors — Paratext
  treats it as a same-character open/close and the marks balance; the Example box is the only
  indicator in that case.
- **OK is disabled, with a red ! beside Continuer required at.** The tooltip reads "Cannot be
  blank if any Quote Continuer is specified." The learner cleared the list while a continuer was
  still set. Set all three continuers to *none* first, then clear the list.

All three scenario-bank projects are already on the Send/Receive server at their starting state;
add the learner as described in Step 5 under the `TAMBA` setup. Prebuilt backups are available from
Kevin, for a learner who can't use Send/Receive. The tables above are reference
for anyone rebuilding a project from scratch, not a required setup step. If you do rebuild one:
put Quotation Rules back to Paratext's defaults (see Overview) before backing up — or create
the project fresh in Paratext 9.5, which saves the defaults on creation. Learners must start
from the defaults, not from the verified configuration.
`VELNA` is new as of this revision (it replaces `RUNDA`'s prior role in Scenario A, so the two
must be distinct projects — do not reuse the `RUNDA` backup for `VELNA`).

---

## Lesson 4 Seeding

The five underlying issues in Exercise 4.1 must be manually introduced into the Phase B `TAMBAB` project text. Seed each error as follows. Note that seed #3 produces **three** separate check results (at 3:10, 3:16, and 3:21) from one broken mark — confirmed in a Paratext 9.5 run — so the project will show **seven** total results from these five seeds, not five.

| # | Location | What to do in the text |
|---|----------|------------------------|
| 1 | Matthew 5:12, 7:27 | Delete the closing `”` (U+201D) in 5:12 and the closing `”` (U+201D) in 7:27 — leave every opening `“` (U+201C) in place, including the continuers and the `“` that reopens the speech at the start of 5:13. With both closing marks gone, Jesus's speech that opens at 5:3 is never closed, which creates an unclosed-quote result reported back at Matthew 5:3. In practice the check reports this as "Closing quote mark is possibly missing before verse [X]," where `[X]` is wherever the next real closing mark in the project happens to fall — confirmed in a Paratext 9.5 run to trace all the way to 7:28. |
| 2 | Luke 4:18 | Insert a stray `“` (U+201C) immediately before the first word of the Isaiah citation. Tamba does not mark narrator scripture citations; the stray mark mimics a translator adding a dialogue opener by mistake. |
| 3 | John 3:16 | Verse 3:16 begins a new `\p` paragraph inside Jesus's speech to Nicodemus, so in Phase A it opens with the First level Quote Continuer `“` (U+201C). Replace that `“` at the start of 3:16 with a straight `"` (U+0022). This one corrupted character breaks quotation tracking on both sides of it: confirmed in a Paratext 9.5 run to produce three linked results — "Quote opened; see following message for error" at 3:10 (the quotation's true start), "Expected continuers [“] are missing OR quote not closed; see preceding message" at 3:16 (the corrupted mark itself), and "Closing quote [ ” U+201D ] found without matching opening. Caused by a missing opening quote, a missing continuer, or incorrectly defined continuer rules" at 3:21 (the orphaned close). Replacing the `"` at the start of 3:16 with `“` (U+201C) and re-running clears all three (verified in Paratext 9.5; replacing it with `‘` is not the fix). |
| 4 | Acts 2:28 | Peter's speech is First level from its opening `“` in 2:14 to its closing `”` at the end of 2:36. In Phase A, 2:25 has an opening phrase, then a `\q1` line (after a `\b`) that starts with `“ ‘` (U+201C U+2018): the `“` is the First level continuer of Peter's speech, not a new opening, and the `‘` opens the Second level. 2:28 closes only the Second level, with `’` (U+2019). The `\p` paragraphs at 2:29 and 2:36 and the `\q1` line in 2:34 also start with the continuer `“`. Delete the closing `’` in 2:28; leave the `“ ‘` in 2:25 in place. In Phase A the Second level is one span across several paragraph breaks, with no close/reopen at the breaks, and it passes the check clean — Tamba's Second level has no continuer, so the span is valid. Removing only the close leaves the Second level unclosed, reported at Acts 2:25 as "Opening quote mark found without matching closing quote mark: ‘" — one result. Learners identify it as a real error and restore the `’` in 2:28. |
| 5 | Romans 1:1 | In a possessive or contraction in the verse text (e.g., *God’s word*), use `’` (U+2019) as the apostrophe. Phase A text has no apostrophes; this one creates the conflict between the Second level closing mark (U+2019) and a word-medial apostrophe, generating a spurious quotation result. Confirmed on a real Paratext 9.5 build: this result is permanent — adding `’` to Word-medial punctuation does not clear it. Do not seed this expecting learners to reach zero results in Romans; Exercise 4.2's completion criteria account for this one exception. |

**If a learner reports 53 results, not 7:** they have ticked **List all quote marks near any Quotation checking errors** in Quotation Rules. Paratext then lists every quote mark near each error as an item of its own (for seed #4, "..... First-level quote continuer: “" at 2:25, 2:29, 2:34 and 2:36, "..... Second-level quote opened, but second-level quote already open: ‘" at 2:34, and so on), and those lines count. Unticked, `TAMBAB` gives 7 results, with ACT 2:25 as a single line. Checked in Paratext 9.5 on 2026-12-03.

After seeding, run the Quotation check and confirm all seven results (five seeds, with #3 producing three) appear before distributing the project to learners. The Exercise 4.1 table already reflects verified Paratext 9.5 message wording for this build; if you rebuild the project from scratch and the wording or locations differ, update that table to match before distributing the course.

---

## General Facilitation Notes

- **Discovery-first ordering:** Each lesson shows the answer key *after* the discovery prompts, not before. Encourage learners to write down their prediction before scrolling to the expected configuration.
- **Scenario C (Waku):** a stretch exercise, for learners who have completed Lessons 1–4 and Scenarios A and B confidently and want a challenge. It adds two things the other scenarios don't: a First level with two opening marks (`“` and, as an alternate, `—`), whose missing em dash floods the check at the defaults with Second level results, and a configured check that finds a real text error (a missing paragraph break, which only the translation team can place) rather than a configuration gap or an apostrophe collision.
