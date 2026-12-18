---
description: Run the stage 6 internal review of one course, push its fixes and post the report on the pull request
argument-hint: [course-slug]
allowed-tools: Read, Glob, Grep, Agent, Bash(python scripts/course_stage.py:*), Bash(python scripts/check_course_package.py:*), Bash(python scripts/quiz_parse.py:*), Bash(git status:*), Bash(git fetch:*), Bash(git log:*), Bash(git rev-parse:*), Bash(git pull --ff-only:*), Bash(git push origin:*), Bash(gh pr list:*), Bash(gh pr view:*), Bash(gh pr comment:*), Bash(gh issue list:*), Bash(gh issue view:*), Bash(gh issue comment:*)
---

You are running **stage 6** of the production pipeline
([`process/stages/06-internal-review.md`](../../process/stages/06-internal-review.md)) for
the person at the keyboard. The review runs here, in their session and on their own Claude
subscription. It needs no API key.

The `internal-reviewer` agent does the review and commits its fixes. You check that the
course is ready for it, then push and post the report. The person should not have to touch
git.

Requested course: `$ARGUMENTS`

## 1. Work out which course

- **A slug was given:** use it.
- **No slug, and this session is on a `course/<slug>` branch:** that's the course
  (`git rev-parse --abbrev-ref HEAD`, then `python scripts/course_stage.py --resolve <branch>`).
- **Neither:** show `python scripts/course_stage.py --all`, ask which one, and stop.

## 2. Check the course is ready

Stop at the first check that fails, and say in plain words what clears it.

1. **On the course's branch.** It must be the one
   `python scripts/course_stage.py --branch-for <slug>` prints. If not, tell them to run
   `/work-on <slug>` first.
2. **Nothing uncommitted.** `git status --short` is empty. Otherwise their edits could end
   up inside one of the review's numbered commits. Offer to commit them first.
3. **Up to date.** `git fetch origin`, then `git pull --ff-only`. If that fails, report it;
   never force, rebase or reset.
4. **An open pull request.** `gh pr list --head <branch> --state open --json number,url`.
   The report is posted there. If there is none, offer to open it.
5. **The SME fact-check passed.** Find the course's tracker issue, trying in order:
   the `Tracker: #N` line in the pull request's description (`gh pr view <pr> --json body`);
   `gh issue list --state all --search "<slug> in:body" --json number,title`; the slug's
   entry in `scripts/_issues.json`; then the open issue whose title is the course's name.
   Older trackers lack the label and the slug, so a search that finds nothing proves
   nothing: if you are not sure which issue it is, ask. Then look through its comments
   (`gh issue view <number> --json comments`) for one starting `SME fact-check: pass`. No
   such comment means stage 5 is still open: stop, and point them at
   `process/stages/05-sme-factcheck.md`.

If commits titled `Internal review #N:` are already on the branch, the review has run
before. Say so and ask whether they want another one. Numbering carries on from the last.

## 3. Run the review

Note the current commit (`git rev-parse HEAD`). Then launch the **`internal-reviewer`
agent** with the course folder and branch, and ask it to return its full report as its
final message.

**Always use the agent; never do the review yourself in this conversation.** This session
may have helped write the course. The agent starts fresh, which is what lets its review
count as independent.

Tell the person it takes several minutes, and not to edit the course meanwhile.

## 4. Check, push and post

1. `git log --oneline <noted commit>..HEAD` lists the new commits. Each should be titled
   `Internal review #N: …` and match a row in the report. `git status --short` should be
   empty. If either is off, say so before pushing.
2. `git push origin <branch>`. If the push fails, stop and report it. Don't post a report
   about changes nobody can see.
3. Post the agent's report, word for word, on the pull request:

   ```bash
   gh pr comment <pr> --body-file - <<'REPORT'
   <the report>
   REPORT
   ```

4. Comment on the tracker issue: *"The internal review has run. Its report, and every
   change it made, is on pull request #<pr>."*

If the agent did not finish, say so plainly and post nothing. Any commits it made are still
only on this computer; ask whether to keep them.

## 5. Output

```
🔎 <slug>: internal review finished

📝 Changes: <N>, each its own commit on course/<slug>
🙋 Needs a person: <each item in one line, or "nothing">
📄 Report: <link to the PR comment>

▶ Next: Read the report. Comment `undo 3` on the pull request for anything to put back,
  answer the "Needs a person" items, then merge once a teammate has approved it.
```

Then say in one sentence what git did, for example: *"The review's changes are saved on
the course branch and on GitHub; your files are still under modules/<slug>/."*

Never merge the pull request or undo an action yourself unless they ask.

After an `undo` comment, GitHub changes the branch, so this computer's copy is behind until
the next `git pull` (`/work-on <slug>` does it).
