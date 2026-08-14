# Python PMT — Initial Diagnostic

**Type:** Diagnostic Assessment  
**Branch:** Python → Core  
**Counts toward 100 projects:** No  
**Assistance:** Teacher Mode remains available  
**Primary goal:** Determine the correct starting difficulty for Project 001.

## 1. Your Task

Build a small command-line **Personal Task Manager** in Python.

The program manages tasks during execution and can persist them between runs.

Do not try to make it impressive. The diagnostic is more useful if you write it naturally using the Python knowledge you actually have.

## 2. Required Features

A user must be able to:

1. Add a task.
2. View all tasks.
3. Mark a task as completed.
4. Delete a task.
5. Save tasks so they survive program restarts.
6. Exit the program cleanly.

Each task must contain at least:

- a title,
- completion state.

Example conceptual data:

```text
Buy groceries      incomplete
Finish assignment  complete
Read book           incomplete
```

You may choose your own interface and commands.

## 3. Persistence

Store the tasks locally.

You decide:

- file format,
- data structure,
- save strategy,
- load strategy.

The program should behave sensibly if no save file exists yet.

## 4. Invalid Input

The program must not crash during ordinary invalid user interaction.

Examples include:

- selecting a task that does not exist,
- entering something invalid where a number is expected,
- attempting to delete from an empty task list.

You decide how errors are communicated.

## 5. Program Structure

Do not put deliberate artificial restrictions on yourself.

Use:

- functions,
- classes,
- modules,
- exceptions,
- standard-library features,

only where you believe they make sense.

Part of the diagnostic is seeing how you naturally structure a program.

## 6. README

Write a `README.md` yourself.

At minimum explain:

- what the program does,
- how to run it,
- its available features.

Do not worry about advanced Markdown yet.

## 7. Git

Create a public GitHub repository.

Suggested name:

```text
python-pmt-diagnostic-task-manager
```

Use normal Git commits while developing.

Do not squash everything into one final commit solely for presentation. I want the history to reflect how you actually worked.

## 8. Testing

Automated tests are **not required**.

Test the application yourself sufficiently to determine that the required behavior works.

If you independently decide automated tests would help, you may add them.

## 9. External Help

Documentation, web research, and asking me questions are allowed.

Do not hide assistance.

If I provide meaningful implementation help, I will account for it in the diagnostic Assistance Profile.

## 10. What I Am Measuring

This diagnostic may provide evidence about:

- Python syntax fluency,
- conditions and loops,
- functions,
- collections,
- input handling,
- file handling,
- serialization,
- exceptions,
- decomposition,
- program state,
- code organization,
- naming/readability,
- Git usage,
- README writing,
- debugging behavior,
- ability to interpret requirements,
- implementation independence.

It is **not expected that you already know all of these well**.

That is precisely what the diagnostic is measuring.

## 11. Do Not Optimize for the Score

Do not look up “best Python task manager architecture” and reproduce it.

Do not deliberately add design patterns, OOP, typing, tests, packages, or abstractions merely because you think I want to see them.

Build the application the way you currently believe it should be built.

An ordinary imperfect solution is more useful for calibration than an artificially sophisticated one.

## 12. Submission

When finished, send me the **public GitHub repository URL**.

I will perform the first formal PMT review and produce:

- diagnostic review,
- strengths,
- weaknesses,
- code-quality assessment,
- Git/GitHub assessment,
- README assessment,
- Assistance Profile,
- initial Python Skill Ledger,
- recommended starting difficulty,
- Python Core curriculum calibration,
- Project 001 assignment.

## Completion Condition

The diagnostic ends only after I review the repository.

It does **not** award a Core Project completion number.