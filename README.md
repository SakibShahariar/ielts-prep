# IELTS Prep — Band 8–9

A collection of IELTS study notes and the OpenCode skills built to support them.
Target band: **8–9** (not merely 8+).

## Structure

```
ielts-prep/
├── grammar/     Progressive grammar course, diagnostic practice and answer keys
├── writing/     Task 1 (classes 1–4), Task 2 (classes 1–3), templates, linkers, model answers
├── reading/     Reading master book (all question types)
├── listening/   Listening master book (all question types)
├── speaking/    Speaking master book (all three parts)
└── skills/      Mirrors of the four OpenCode skills
```

## What is where

### grammar/
- `IELTS-Grammar-Master-Book.md` — progressive grammar course covering sentence structure, agreement, countability, articles, prepositions, tense, clauses, punctuation, IELTS task grammar, editing and practice exercises. This is a living resource and will be expanded with new lessons and review sets.

### writing/
- `IELTS-Writing-Task1-Band8-9-Notes.md` — master file: all Task 1 classes, synonym bank
- `IELTS-Writing-Task2-Band8-9-Notes.md` — consolidated master file: Task 2 classes 1–3
- `ielts-writing-task2-class2-notes.md` and `ielts-writing-task2-class3-notes.md` — standalone class notes retained alongside the consolidated master
- `IELTS-Exam-Day-Memorisation-Templates.md` — the single memorisation template for Task 1 and the single memorisation template for Task 2
- `task1-templates-by-type.md` — Task 1 visual-type examples and detailed language reference
- `ielts-writing-linkers-and-synonyms.md` — linkers and adjective/adverb tables
- `task1-model-answers-practice.md` — full Band 8–9 model essays
- `ielts-writing-lecture1-handout.md` — Mentors Lecture 1 handout, extracted and upgraded
- `ielts-writing-lecture2-handout.md` — Mentors Lecture 2 handout, line graphs/tables/data language
- `ielts-writing-lecture3-handout.md` — Mentors Lecture 3 handout, processes/maps/body language
- `ielts-writing-lecture4-handout.md` — Mentors Lecture 4 handout, Task 2 types/band descriptors/thesis
- `ielts-writing-lecture5-handout.md` — Mentors Lecture 5 handout, causes/effects, double questions, editing/language
- `archive/` — older duplicate per-class files, kept for reference

### reading/, listening/, speaking/
One master Band 8–9 book per section, each built from official IELTS sources.

### skills/
- `ielts-writing-teacher` — grades essay responses against the descriptors and uses the grammar course to diagnose recurring accuracy problems
- `ielts-reading-coach` — reviews answers with passage evidence
- `ielts-listening-coach` — reviews answers with transcript evidence
- `ielts-speaking-coach` — grades spoken answers against the official Band 8/9 descriptors

## Working locally

The four study folders are available at their original short paths via symlinks:

```
~/ielts-writing  ->  ielts-prep/writing
~/ielts-reading  ->  ielts-prep/reading
~/ielts-listening ->  ielts-prep/listening
~/ielts-speaking ->  ielts-prep/speaking
```

Edits made through those paths are made directly inside the repo — no manual copying needed.

**Skills are different.** OpenCode loads skills from `~/.config/opencode/skills/`. The copies
in `skills/` are a mirror. After changing a skill locally, sync it with:

```bash
cd ~/ielts-prep
cp -r ~/.config/opencode/skills/<skill-name> skills/
git add -A && git commit -m "Update <skill-name> skill" && git push
```

## Status

- Grammar: first 16-unit master course and diagnostic practice set added; ongoing expansion planned
- Task 1 classes 1–4: captured and upgraded to Band 8–9
- Task 2 classes 1–3: captured and consolidated; further classes may be added
- Reading, Listening, Speaking: complete master books

All model answers are for learning patterns — never memorise them in the exam.
