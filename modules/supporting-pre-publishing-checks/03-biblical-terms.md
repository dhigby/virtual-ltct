# Lesson 3: Biblical Terms

**Estimated time:** 25 minutes

**Purpose:** Support a team through the Biblical Terms renderings. Like the wordlist in Lesson 2, this list can look finished when it is not, and Paratext cannot show you the difference. You learn to spot this, ask the right questions and coach the team to a real fix, without touching their keyboard.

## Learning objectives

You will be able to:

- Recognize an unfinished Biblical Terms list: blank renderings presented as done, or old and duplicate renderings that were never cleaned up.
- Coach the team to complete and clean up the Biblical Terms list.
- Diagnose a Project Biblical Terms list that is too big and slows Send/Receive or performance, and advise the team on right-sizing it.

## Connect

**✏️ Reflection:** In Lesson 2, a wordlist with zero Incorrect words still might not have been checked. Now imagine a team tells you, "We did the Biblical Terms." What would you need to see before you believe them?

## Content

### Blank renderings

Every term in the Biblical Terms tool starts with a gloss and a **blank rendering**. The gloss is in English, or in the source language of a localized version. The blank rendering is highlighted (for example, in orange). It shows the text "Double click to enter rendering(s) from project text."

This is **not a bug**. It is the tool's normal starting state. The team's task is simple: work through the list and add a rendering for each term from their own project text.

![A Biblical Terms row still at its default state: orange highlight, "Double click to enter rendering(s) from project text."](assets/ss-02-blank-bt-row.png)

*A term still at its default, unfilled state — not an error, just unfinished.*

The risk is that a team presents a partly-done list as "done". This is a false-clean result. Do not just look over the list. Check the **Found** column on each row, for example "2/2" found, against a row that is still blank.

- **Diagnose:** Open the list and check the Found count row by row. Do not trust a general "we did the Biblical Terms".
- **Coach:** The team fills in the remaining blank rows themselves, from their own project text.

### Old and duplicate renderings

A term can collect several renderings over time. Many of them may no longer be found in the current text. For example, the team adds a correct rendering later, but never deletes the old one. The old one may be wrong. This clutters the list. It becomes hard to tell which rendering the team means to use now.

![A Biblical Terms row for "adikos" showing three candidate renderings ("da bad guys," "no on us," "no do da ting") but a Found count of only 2/11.](assets/ss-02-term-only-2-renderings-used.png)

*Renderings pile up over time — the Found column tells you which one is actually live.*

- **Diagnose:** Look for terms with several renderings. Use the Found count to see which ones are still in the text and which are old leftovers.
- **Coach:** The team reviews all the renderings for the term. They confirm which ones are current and correct. By this stage every context has been translated. So a rendering that is not found anywhere in the text is an old leftover. They remove those themselves.

> **NOTE:** A less common pattern is a rendering that is only the first word of the verse, repeated across a term's occurrences. A support.bible programmer says the likely cause is Paratext's **Guess Renderings** feature. The team probably ran it before the project had enough translated text. With too little data, it can guess the verse's first word as the rendering. This happens automatically, so the translator may not notice it. Do not start your check with this pattern. But if you see it, this is the likely cause.

> **TIP:** To find this pattern quickly, open a term's occurrences. Step through them with the **down arrow**. You do not need to read each one closely. A rendering that is just the verse's first word stands out when you move through the list quickly.

### Project list size

In one field case, a consultant **added the entire "All Biblical Terms" list into the Project Biblical Terms list**. This is different from selecting a list to view it. Adding puts every term into the project itself.

Paratext's help describes the two lists like this:

- **All Biblical Terms** lists every Greek, Hebrew and Aramaic term that occurs 500 times or less in the original text. This can be tens of thousands of entries, depending on the project's scope. The SME has seen a whole-Bible project where this list had about 20,000 entries.
- **Major Biblical Terms** is a curated subset of just over 8,500 terms, organized into semantic domains.

So adding the whole "All" list loads tens of thousands of entries, not a few thousand. This makes the project bigger and slows Send/Receive and performance. The slowdown comes from **adding** the terms to the project list. It does not come from viewing a large list.

It was **hard to convince the team** of this cause. A non-technical team does not easily connect "we added a big list of terms" with "Send/Receive is now slow". The size of the list is not easy to see from inside the tool.

- **Diagnose:** Check whether the Project Biblical Terms list has grown far beyond the terms the project actually uses.
- **Advise:** Help the team **right-size** it. The project list should hold the terms relevant to their translation, not the full reference list.

### Several separate lists

The Open Biblical Terms List dialog holds several separate lists. They include:

- Major Biblical Terms
- All Biblical Terms
- NT Key Biblical Terms
- Inclusive/Exclusive Pronouns
- Younger/Older Siblings, and others.

**Numbers** is another separate entry there (see Lesson 5). There is no Measures list. A new combined list for numbers, weights and measures is replacing the older Numbers list. Not every team's Paratext version will have it at the same time. So do not assume that every project's lists look the same, or behave the same way.

![The Open Biblical Terms List dialog, showing Major Biblical Terms, All Biblical Terms, Numbers, and other lists as separate entries.](assets/ss-02-bt-choose-list.png)

*Numbers is its own entry here, separate from the other lists.*

**Key takeaways**

- Blank renderings are the normal starting state in Biblical Terms, not a bug. Check the Found column row by row to confirm the list is really complete.
- Old and duplicate renderings pile up. Coach the team to remove the ones no longer found in the text.
- Adding a huge list to the Project Biblical Terms slows Send/Receive. Help the team right-size it.
- You diagnose and coach. The team makes the fixes. You never touch their keyboard.

## Challenge

**✏️ Try this:** Three short exercises on this lesson. Try each one without looking back. Then check your answers against the Content section above.

1. **Sort two rows.** For each row, write what it tells you and what you check to confirm it.
   - Row A has a highlighted rendering with the text "Double click to enter rendering(s) from project text."
   - Row B has five renderings on one term. Most of them are no longer found in the text.

   Then say which row is the tool's normal starting state, and which shows something that needs cleaning up.
2. **Find the column.** Open the Biblical Terms list in a project you support. Pick one row. Look at its **Found** count and its rendering(s). Write which state the row is in: blank default, one current rendering, or several renderings to review. One row is enough.
3. **Explain it to the team.** A team says, "We only opened the All Biblical Terms list. Why is Send/Receive slow?" Write two or three sentences you could say to them. Explain the difference between selecting a list to view it and adding it to the project. Use the list sizes from this lesson.

## Change

**✏️ Reflection:** Which of the problems in this lesson is most likely with a team you support now: blank renderings, old renderings, or a project list that is too big? Why?

**Next step:** The next time you look at Biblical Terms with a team, check the Found counts. Do not accept a general "we did the Biblical Terms".

**Coming up:** Lesson 4 covers parallel passages. Your job there is to confirm the check ran against the team's own agreed approach. Then you route what it finds back to the team. You do not judge the language yourself.
