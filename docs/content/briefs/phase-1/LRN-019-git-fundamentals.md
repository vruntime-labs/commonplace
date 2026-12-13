# LRN-019 — Git Fundamentals: Commits, Branches and Merging

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Tutorial / Guide  
**Proposed category:** Developer Fundamentals  
**Proposed slug:** `git-fundamentals`  
**Proposed route (not implemented):** `/commonplace/learn/git-fundamentals/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / Git reviewer:** Unassigned

## Purpose

Help readers understand Git's model of snapshots and references while completing a safe local branching workflow. Explain what changes when a command runs, rather than presenting a command list without a mental model.

## Audience and prerequisites

- **Reader:** Beginners learning version control and developers who use Git but want a stronger understanding of staging, commits and merging.
- **Prerequisites:** A terminal or Git GUI and a basic understanding of files and folders. Git installation steps can be a short prerequisite note, not the focus.
- **Learning outcomes:** Explain the working tree, index and repository; create and inspect commits; understand branch pointers and HEAD; merge divergent work; and resolve a simple conflict safely.

## SEO brief

- **Primary keyword:** `Git fundamentals`
- **Secondary queries:** `Git staging area vs working tree`; `Git fast-forward vs merge commit`; `how to resolve a Git merge conflict locally`
- **Intent:** Informational / hands-on beginner tutorial. Check target SERPs for the preferred walkthrough format before drafting.
- **Observed format sample:** Pro Git uses a worked feature/hotfix scenario with command output and branch diagrams; the official `git merge` manual explains behavior and options.
- **SEO title:** Git Fundamentals: Commits, Branches and Merges (46 characters)
- **Meta description:** Learn how Git commits, branches, staging, and merges work through a safe local workflow and practical command examples. (119 characters)
- **Slug:** `git-fundamentals`
- **Proposed H1:** Git Fundamentals: Commits, Branches and Merging

## Editorial angle

Use a disposable local repository and a tiny text or HTML project. Before each command, ask the reader to predict what changes: working tree, index, HEAD or a branch reference. Demonstrate a fast-forward, a divergent merge and one deliberately created conflict. The article should explain Git's model as well as the workflow.

## Outline

1. **What problem does Git solve?** Introduce version history and collaboration without treating Git as a cloud hosting service.
2. **What are the working tree, staging area and repository?** Show the three areas and how a file moves between them.
3. **What does a commit record?** Explain snapshots, parent commits, messages and identity metadata.
4. **What is a branch, and what does HEAD point to?** Explain branch references as movable pointers to commits.
5. **How do you create and merge a branch?** Walk through a feature branch and compare fast-forward with a merge commit.
6. **What is a merge conflict?** Create one safely, inspect conflict markers, resolve it and complete the merge.
7. **How do you inspect and undo mistakes safely?** Introduce status, log, diff and restore/reset with careful scope notes; avoid destructive command recipes without warnings.
8. **How can you practise a complete workflow?** Provide a repeatable local exercise and a state diagram.

## Required examples and practice

- A command sequence using a disposable directory and local repository.
- `git status`, `git diff`, `git add`, `git commit`, `git branch`, `git switch`, `git log` and `git merge`.
- A branch diagram with commits and branch pointers.
- A fast-forward and a divergent merge example.
- One conflict with before/after file contents and the exact completion steps.
- A reader exercise: predict repository state after each command, then compare with `git status` and `git log --graph`.

## Accuracy guardrails

- A commit records a snapshot; it is not merely a patch or a list of changed lines.
- A branch is a reference to a commit, not a separate copy of the project.
- Merging does not always create a merge commit; fast-forward behavior depends on history and options.
- Do not assume the default branch is named `main` or `master`.
- State the tested Git version. If using `git switch`, note that readers may encounter older `git checkout` workflows.
- Treat `reset --hard`, force-push and destructive cleanup as advanced operations; do not include them as casual beginner fixes.

## Internal links

Planned relationships only; create links when destinations exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-021 — Debugging: A Systematic Approach | Inspecting regressions | Compare a working revision and investigate a change. |
| LRN-007 — HTML Semantics and Accessible Interfaces | Practice repository | Use a small, understandable markup change as the sample project. |

## Further reading / primary sources

- [Pro Git — Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
- [Pro Git — Basic Branching and Merging](https://git-scm.com/book/en/Git-Branching-Basic-Branching-and-Merging)
- [Git — git commit](https://git-scm.com/docs/git-commit)
- [Git — git merge](https://git-scm.com/docs/git-merge)

## Reader experience and accessibility

- Use diagrams with textual explanations of every branch and commit state.
- Distinguish commands from their output using labels, not color alone.
- Keep command examples copyable and avoid shell prompts that could be accidentally pasted.
- Mark destructive commands clearly and explain their effects before showing them.

## FAQs to validate before drafting

- What is the difference between Git and GitHub?
- What is the Git staging area?
- What is a Git commit?
- What is a fast-forward merge?
- How do I resolve a merge conflict?

## Internal CTA

Invite readers to use the debugging guide when investigating a regression after a change. Link to the HTML guide for a small practice change after both pages exist.

## Verification before publication

- Run every command sequence in a fresh disposable repository.
- Record the Git version and operating system/shell used.
- Check that no example can overwrite the reader's existing work.
- Have an experienced Git user review branch diagrams, merge states and conflict resolution.
