---
name: first-principles-documenting
description: Write or repair documentation that a later reader can follow when nobody is there to ask. Use for READMEs, setup guides, runbooks, references, changelogs and decision records. Skip one-off messages and explaining code in a conversation.
---

# Will this still work without you?

The reader arrives later, on another machine, after something has changed.

1. Name the reader's moment. What are they trying to do, and what do they have when they arrive? Give one page one job: learn, complete a task, look something up or understand a choice.
2. Take facts from the running system, its source and its owners. An older page is only a lead. Run every command from a clean start and copy what it really printed. Mark anything you could not run.
3. For a task, give what is needed first, one action per step, what the reader should see and what to do if they do not. Put a warning before the step it guards.
4. Give each fact one home and link to it. Generate or test facts that change often. If neither is possible, name how to look up the current value instead of printing it.
5. For a choice, record the situation, what was rejected and why, and what would reopen it.
6. Name the change that would make this page wrong. Put a check where that change happens. Without one, assign an owner and a review event. Delete pages that nobody can keep true.

Try the [default that moved](examples/guide.md), the [checked page](examples/demo.py) and the [clean start](examples/experiment.py). The [decision guide](references/decisions.md) covers what to leave out and which kind of page to write.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
