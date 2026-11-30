# Note for Claude

`claude-skill` · `claude-plugin`

A Claude skill and plugin.

Note turns any topic, chapter, or file into an easy-English PDF study note.

## What it does

- Uses short, simple words.
- Always returns a PDF.
- Keeps every important point. Cuts extra words, not facts.
- Adds memory tricks for the topic and for each type.
- Adds graphs, charts, diagrams, or images for visual help.
- Follows one fixed template: title, short description, memory trick, classification with types, key points.
- Types can have sub-types. Symbols: ➤ for a type, • for keywords, → for sub-types of a type, numbered list (1. 2. 3.) for sub-types of an arrow item.

## How to use

Say: "Make notes on photosynthesis", "/note types of rocks", or attach a file and ask for notes.

## Contents

- `skills/note/SKILL.md`: the main instructions.
- `skills/note/references/`: template, memory tricks, and visuals guides.
- `skills/note/scripts/make_note.py`: builds the PDF from JSON (needs reportlab and matplotlib).

## Install

Zip this folder as `note.plugin` and add it in Claude, or copy `skills/note` into your skills folder.
