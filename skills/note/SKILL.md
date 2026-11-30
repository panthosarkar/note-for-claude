---
name: note
description: Makes easy-English PDF study notes on any topic, with memory tricks, graphs and images. Use when the user says "make notes", "note on", "/note", "study notes", "summarize into notes", "make a PDF note", or gives a topic, chapter, or file and wants short, easy notes to learn from.
---

# Note

Turn a topic, chapter, or attached file into a PDF study note. The note must be easy to read, complete, and easy to remember.

## Rules (always follow)

1. **Easy words.** Use short, simple English. Prefer "use" over "utilize". Explain any hard term in the same line in plain words.
2. **PDF output.** Always deliver a PDF file with SendUserFile. Never reply with the note only as chat text.
3. **Do not skip important points.** Cover every key fact, definition, type, step, formula, date, and example in the source or topic. If unsure whether a point is important, keep it.
4. **Cut words, not information.** Shorten sentences and drop filler. Keep every fact. One fact per bullet.
5. **Memory tricks.** Give at least one memory trick per main topic (acronym, rhyme, story, or picture link). Add a small trick for each classification type when it helps. See `references/memory-tricks.md`.
6. **Visuals.** Add at least one graph, chart, diagram, or image where it helps understanding. Use a flow diagram for steps, a comparison chart for types, a graph for numbers or trends. See `references/visuals.md`.
7. **Easy explanation.** Add a one-line "In simple words" line for hard ideas.

## Workflow

1. **Get the material.**
   - If the user attached a file or link, read it fully first.
   - If the user gave only a topic, search the web for current, correct facts. Do not write from memory for facts that can change.
   - If the topic is too wide or unclear, ask one short question (class level or exam focus), then continue.
2. **List every important point** before writing. Group them. Find classifications (types, kinds, stages, parts).
3. **Write the note** in the template below. Full detail in `references/template.md`.
4. **Make visuals** with matplotlib (charts, flow diagrams). Use real images only when they help and are not copyrighted people or characters. Save as PNG.
5. **Build the PDF** with `scripts/make_note.py`. Pass it a JSON file that follows `references/template.md`. Run: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/note/scripts/make_note.py note.json output.pdf`
6. **Check the PDF.** Open it, check every page renders, text is not cut, and images show. Check no important point was skipped against your list from step 2.
7. **Deliver** the PDF with SendUserFile. Add one short line: topic name and page count.

## Template (exact order)

```
# [Main Topic]
[Short description: 1-2 easy lines]
Memory trick: [trick for the whole topic]

(If the topic has classification:)
<u>[Classification name]</u>
➤ **Type 1** : [short description]          <- level 1: angle arrow
   • keyword or point                       <- bullet
   • keyword or point
   Trick: [small memory trick]
   → **Sub-type 1.1** : [short description] <- level 2: straight arrow
      • keyword or point
      1. **Sub-sub-type** : [short description]   <- level 3: numbered list
         • keyword or point
      2. **Sub-sub-type** : [short description]
   → **Sub-type 1.2** : [short description]
➤ **Type 2** : [short description]
➤ **Type N** : [short description]

Key points
➤ 1 : [short description]
➤ 2 : [short description]
.
➤ N : [short description]
```

Symbol rules:
- Underline the classification name.
- Level 1 types use the angle arrow ➤ with a bold name.
- Keywords and plain points use a bullet •.
- If a type has its own sub-types, show them with the straight arrow →, one level deeper.
- If a straight-arrow item has its own sub-types, show them as a numbered list (1. 2. 3.). Go deeper with the same numbered style.
- Every level follows the same format: bold name, colon, short description, bullets, optional trick.
- If there is no classification, skip that block and go to Key points.
- Key points list the most important facts to remember, numbered.
- Keep this order and these symbols in the PDF.

## Quality check before sending

- Easy words only? Hard word left unexplained?
- Every important point present?
- Memory trick for main topic and for types?
- At least one visual, placed near the text it explains?
- Template order and symbols correct?
- PDF opens, no cut text, no blank pages?
