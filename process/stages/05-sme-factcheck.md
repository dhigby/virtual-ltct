# Stage 5 — SME fact-check

**Board status:** `SME Check` · **Who:** SME · **Tool:** human review

The alignment check confirms the content is *structurally* sound; this stage confirms it is
*true*. A subject-matter expert verifies every tool name, version, procedure, and field
detail against reality.

## Entry criteria

- The alignment check ([stage 4](04-alignment.md)) passed.
- Move the board status to `SME Check`.

## Who does this

An SME with real field experience in this course's domain. The design doc's
**Author is the SME** row, answered at stage 1, says who:

- **`Yes`**: the Author may do this fact-check themselves.
- **`No — SME: <name>`**: **that person does it, not the Author.** This matters more now
  that stage 6 is an agent review: the agent checks whether the course *teaches*, not
  whether it is *true*, so when the Author isn't the SME, this stage is the only time
  someone who knows the subject reads the finished course.

The pass comment below is what **clears the course for the stage-6 agent review**, so post
it only when the course really is accurate.

## How

**Read the course on its review site:**

```
https://competencies.languagetechnology.org/review/<course-slug>/
```

That is the whole course as a browsable web page -- no GitHub account, no checkout, no
reading a diff. It rebuilds from the course's branch a couple of minutes after each push,
so it is always current. (Running locally instead: `/review-site <course-slug>`.)

Read the lessons and quiz against the design doc's **SME knowledge notes** and against your
own knowledge of the domain. Check specifically:

- Tool names, versions, menu paths, and procedures are correct and current.
- **Screenshots show what the surrounding text says they show,** and show a version of
  the tool a learner will recognise. A shot that has drifted from the current release is
  worse than no shot, because the learner trusts it over the prose.
- Field scenarios are realistic for consultants working with translators and language
  workers in the field.
- No factual claim is wrong, outdated, or oversimplified to the point of being misleading.

Make (or request) corrections directly in the content. When it's accurate, add a comment to
the tracker issue in this format:

```
SME fact-check: pass — <your name>, <YYYY-MM-DD>
Corrections made: <bullet list, or "none">
```

## Exit criteria

- A `SME fact-check: pass` comment is on the tracker issue.
- Any corrections are committed.

## Then

- ✅ Tick **"5. SME fact-check passed"** on the tracker issue.
- Tell the Author it passed: nothing starts by itself. They run `/internal-review <slug>`
  when they're ready.
- Go to [Stage 6 — Internal review](06-internal-review.md).
