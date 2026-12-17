# Stage 6 — Internal review

**Board status:** `Internal Review` · **Who:** the `internal-reviewer` agent, then the Author · **Tool:** automatic, on the course's pull request

The final read for pedagogy, tone, consistency and learner-readiness before the course is
piloted. An **agent** does this review, not a person (decided 2026-12-01; see
[`INTENT.md`](../../INTENT.md)). It counts as one of the course's two independent reviews;
the Design Approver's sign-off at stage 2 is the other.

The agent doesn't just comment: **it makes the fixes itself**, and its report lists every
change it made. You read the report and put back anything you disagree with.

## Entry criteria

- Alignment check passed ([stage 4](04-alignment.md)) and SME fact-check passed
  ([stage 5](05-sme-factcheck.md)).
- The course has an open pull request from its `course/<slug>` branch.
- Move the board status to `Internal Review`.

## How it starts

**By itself.** When the SME posts `SME fact-check: pass — …` on the tracker issue (stage
5), the review starts within a minute or two. It takes several minutes. When it finishes:

- its changes are on the course branch, one per numbered action;
- its **report** is a comment on the course's pull request;
- the tracker issue gets a note pointing at the report;
- the review site rebuilds, so you can read the corrected course.

If it doesn't start (for example, an older tracker issue that doesn't record the course's
folder slug), a maintainer starts it from the repo's **Actions** tab: **Internal review
(agent) → Run workflow**, giving the slug. The same button re-runs a review.

## What it does and doesn't touch

It **fixes**: wording, clarity, order, tone, consistent terms, formatting, broken
cross-references, a missing or mislabelled Connect / Content / Challenge / Change phase, an
ambiguous quiz question or an implausible wrong answer, a lesson that doesn't match the quiz
or scenario that tests it.

It **never changes**, and lists under *Needs a person* instead:

- anything in or about a local language (it cannot read these languages);
- tool facts the SME confirmed at stage 5: versions, menu paths, settings, procedure steps;
- the design: objectives, competencies, target level, the lesson list;
- which answer is correct in the quiz;
- field stories, beyond grammar.

The full rules are in [`.claude/agents/internal-reviewer.md`](../../.claude/agents/internal-reviewer.md).

## What the Author does

1. **Read the report** on the pull request. Each change has a number, the file, what
   changed and why. To see a change in place, open the PR's **Commits** list: each one is
   titled `Internal review #N: …`.
2. **Undo anything you disagree with** by commenting on the pull request:

   ```
   undo 3
   ```

   or `undo 2, 5` for several. A minute or so later a reply says what was undone. No git
   needed. If a reply says a change could not be undone automatically, a later change
   touched the same lines: undo that one first, or ask the maintainer.
3. **Answer the *Needs a person* items.** Send tool-fact questions to the SME; deal with
   the rest yourself.
4. **Merge the pull request** when you're satisfied and a teammate has approved it on
   GitHub (anyone with write access except you). That merge is the exit signal for
   this stage.

## Exit criteria

- The agent's report is on the pull request.
- Every *Needs a person* item is answered.
- The course PR is merged to `main`.

## Then

- ✅ Tick **"6. Internal review passed"** on the tracker issue.
- Go to [Stage 7 — Pilot](07-pilot.md).
