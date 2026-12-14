# IELTS Prep — Band 8–9

A structured IELTS study repository with four skill guides, a progressive grammar course and companion OpenCode coaching skills.

**Target:** develop the skills needed for Band 8–9 through accurate practice—not memorised essays or unnecessarily complicated vocabulary.

## Start here

Choose one skill and follow its recommended study path. Each section has one main master resource; you do not need to read every supporting file.

| Skill | Main resource | Focus |
|---|---|---|
| Writing | [Writing study guide](writing/README.md) | Task 1, Task 2, exam-day structures, vocabulary and practice |
| Grammar | [Grammar master book](grammar/IELTS-Grammar-Master-Book.md) | Sentence structure, articles, agreement, countability, prepositions and editing |
| Reading | [Reading master book](reading/IELTS-Reading-Band8-9-Master-Book.md) | Question types, passage evidence and answer review |
| Listening | [Listening master book](listening/IELTS-Listening-Band8-9-Master-Book.md) · [Audio-backed practice resources](listening/IELTS-Listening-Audio-Practice-Resources.md) | Question types, prediction, real recordings, answer keys and transcript review |
| Speaking | [Speaking master book](speaking/IELTS-Speaking-Band8-9-Master-Book.md) | Parts 1–3, fluency, vocabulary and pronunciation |

## Bangladesh test-day information

If you are booking IELTS in Bangladesh, read the [Bangladesh test-day guide](exam/Bangladesh-Test-Day.md) before choosing a delivery option. It distinguishes the legacy paper-based test from the newer computer-delivered option with Writing on Paper and links to official booking information.

## Recommended way to study

1. Choose the skill you are practising.
2. Read its main guide rather than jumping between multiple notes.
3. Complete a timed exercise.
4. Review errors and record recurring weaknesses.
5. Revisit only the supporting reference that addresses those weaknesses.

For Writing, the [Writing study guide](writing/README.md) identifies the five core resources and explains when to use the additional lesson notes.

For a repeatable weekly routine, use the [IELTS progress tracker](study/IELTS-Progress-Tracker.md) to record timed practice, recurring errors and next-week priorities. It is a study log, not an official band calculator.

## OpenCode coaching skills

The `skills/` directory contains repository copies of four coaching skills:

- `ielts-writing-teacher` — evaluates writing against IELTS criteria and diagnoses recurring language issues.
- `ielts-reading-coach` — reviews answers using passage evidence.
- `ielts-listening-coach` — reviews answers using transcript evidence.
- `ielts-speaking-coach` — reviews spoken responses against IELTS speaking criteria.

These are skill definitions and supporting references, not additional study books.

## Local setup

The four study folders can be exposed at their original short paths through symlinks:

```text
~/ielts-writing   -> ielts-prep/writing
~/ielts-reading   -> ielts-prep/reading
~/ielts-listening -> ielts-prep/listening
~/ielts-speaking  -> ielts-prep/speaking
```

Edits through these symlinks are edits to the repository itself.

OpenCode loads skills from `~/.config/opencode/skills/`. The copies in `skills/` are repository mirrors. After editing a local skill, sync it from the repository root:

```fish
cp -r ~/.config/opencode/skills/<skill-name> skills/
git add -A
git commit -m "Update <skill-name> skill"
git push
```

## Repository organisation

- `writing/`, `grammar/`, `reading/`, `listening/`, `speaking/` — learner-facing study material.
- `skills/` — OpenCode coaching skill definitions and their references/templates.
- Supporting lesson notes and archived copies are retained where they provide original examples or historical context. They are not all required reading.

## Study principle

**Understand → practise → review → correct → repeat.**

A high band depends on answering the task accurately and communicating clearly. Vocabulary range and complex grammar help only when they are used naturally and correctly. Model answers are for analysis; do not memorise them as complete essays.
