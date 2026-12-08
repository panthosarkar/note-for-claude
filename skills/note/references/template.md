# Note template and JSON format

## Layout of the PDF

1. Title: `# [Main Topic]`
2. Short description (1-2 easy lines)
3. Memory trick box for the whole topic
4. Classification block, if the topic has types:
   - Classification name, underlined
   - Each type: angle arrow ➤, bold type name, colon, short description
   - Under each type: keywords and points marked with a bullet •
   - If a type has sub-types: show them with a straight arrow →, one level deeper
   - If a straight-arrow item has sub-types: show them as a numbered list (1. 2. 3.)
   - Every level uses the same format: bold name, colon, short description, bullets, optional trick
   - Optional small memory trick under a type
   - Optional visual (chart or diagram) after the block
5. Key points: numbered with the angle arrow, `➤ 1 :`, `➤ 2 :` and so on
6. Optional "In simple words" line under any hard idea

## JSON input for scripts/make_note.py

```json
{
  "title": "Photosynthesis",
  "description": "Plants make food from sunlight, water and air.",
  "memory_trick": "SLOW: Sun, Leaf, Oxygen out, Water in.",
  "classification": {
    "name": "Types of photosynthesis",
    "types": [
      {
        "name": "C3 plants",
        "description": "Most common plants.",
        "points": ["First product has 3 carbon atoms", "Examples: rice, wheat"],
        "trick": "C3 = common",
        "subtypes": [
          {
            "name": "Temperate C3",
            "description": "Grow in cool places.",
            "points": ["Examples: wheat"],
            "subtypes": [
              {"name": "Cereals", "description": "Grain crops.", "points": ["Rice, wheat"]}
            ]
          }
        ]
      }
    ]
  },
  "images": [
    {"path": "chart1.png", "caption": "Light and food made", "after": "classification"}
  ],
  "key_points": [
    "Needs light, water and carbon dioxide",
    "Gives out oxygen"
  ]
}
```

Fields:
- `title`, `description`, `memory_trick`: text.
- `classification`: optional. Leave out if the topic has no types.
- `images`: optional list. `after` is `"intro"`, `"classification"`, or `"key_points"`. Default `"classification"`.
- `key_points`: list of short lines.
- Any type may have `points` (list), `trick` (text) and `subtypes` (list of types with the same fields), all optional. `subtypes` can nest as deep as needed. Level 1 shows ➤, level 2 shows →, level 3 and deeper show numbers.
- Any type may also have `images` (list of `{"path": "...", "caption": "..."}`). The diagram prints right under that type's points, before its subtypes. Use this for a diagram or worked-example figure that explains that exact point. Use the top-level `images` only for overview figures.
- Add `"simple"` (text) to a type or to the top level for an "In simple words" line.

## Writing rules

- One fact per bullet. Short bullets.
- Keep numbers, dates, names and formulas exact.
- Do not drop a fact to save space. Add pages if needed.
