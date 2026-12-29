---
name: diagrams
description: Use when explaining how something works, or when the user asks to create, edit, review or choose a diagram, or to visualize a process, system, architecture, lifecycle, data model, timeline or comparison.
---

# Diagrams

- In a chat reply: SVG if the app shows it, else Mermaid if the app renders it,
  else plain text.
- In a Markdown file: always write a `mermaid` block, never an SVG.

Use another format only if the user asks for it.

An explanation of calls, steps, states or structure needs a diagram, even when
the user does not ask for one: do not put it in a table instead. A short fact
needs neither, just a sentence.

## Choose the type

Start from the question the reader needs answered:

| The reader asks | Use |
|---|---|
| Who calls whom, in what order? | Sequence |
| What are the steps, decisions or data flows? | Flowchart |
| What are the parts and boundaries of the system? | Flowchart with group frames |
| What is the life of one thing (order, subscription, ticket): its states and what changes them? | State |
| How is the data related? | ER |
| Who owns each step? | Swimlanes |
| What happens when? | Gantt with durations, timeline without |
| How do the options compare? | Markdown table, no diagram |

If none fits, read [the selection catalog](references/diagram-selection.md).

## Show it in the chat

Pick the format from what you know of the app: your system instructions and
your tools. Use the first row that applies:

| Where you are | How to show the diagram |
|---|---|
| Delta, even started from a terminal | SVG: save the file, then `![description](/absolute/path.svg)` |
| Freehand, even started from a terminal (`freehand -p`) | SVG: save the file, run `sips -s format png x.svg --out x.png`, then `![description](/absolute/path.png)` |
| Codex desktop app (your instructions have a "Codex desktop context") | SVG through the `visualize` **skill**, which is not in the tool list: read its `SKILL.md`, put the SVG in its HTML fragment and reference the file the way it says. Never `![…](….svg)` here |
| Any other app in a terminal: your instructions say so, or `TERM_PROGRAM` or `REX_BLOCK` is set (check with `echo "$TERM_PROGRAM $REX_BLOCK"`) | Plain text, see below, **even if a drawing tool or skill such as `visualize` is available**: its result cannot show there |
| A tool or skill draws visuals in the chat (`show_widget`, `visualize`) | SVG: use the tool, with the SVG as content |
| A graphical app that you know renders Mermaid | Fenced `mermaid` block |
| You are not sure | Plain text |

If the SVG fails, go down to the next row that applies. Never show Mermaid code
in a terminal: it stays code. Plain text is readable everywhere, so it is the
safe choice when in doubt.

### Plain text

1. Write the diagram in Mermaid to a `.mmd` file and run
   `node <this skill's folder>/scripts/text.mjs /absolute/path.mmd`.
2. Copy its output into your reply, in a fenced block opened with `text` and the
   diagram type, also when you draw by hand: ` ```text sequence `,
   ` ```text er `. The user does not see tool output.
3. If it exits with an error, fix what it reports: shorten labels, put a lost
   label back by hand, or draw the whole diagram by hand in the same style with
   box characters (always for ER and Gantt). Draw a state diagram as a
   flowchart, one box per state, but keep `text state` on the fence.

Stay under 90 columns. There is no color, so no legend.

In a Rex terminal (`REX_BLOCK` is set), when the diagram is too wide or dense
for text or the user asks for an image, run
`python3 <this skill's folder>/scripts/show.py /absolute/path.svg` (also takes
`.mmd` and `.png`): it opens the image in a pane beside the chat.

Save files in the session's scratch folder, else in `/tmp`, never in the
project. Start every file name with the diagram type, `visualize` files too:
`sequence-oauth-login.svg`, `flowchart-web-app.html`.

## Draw it

- Answer one question per diagram; split separate questions into several.
- Use short labels. Add only the text needed to understand the diagram.
- Color by role, such as own system, external service or data store: same role,
  same color, four colors at most, explained in a small legend. With a single
  role, use one color and no legend. Keep group frames neutral.
- For a proposed change, color by new, updated and unchanged instead.
- For a real system, check the code or docs first. Never invent a component.

For an SVG:

- Set `viewBox`, `width` and `height`, 700 to 900 wide, and start with a white
  rounded background so it is readable in light and dark mode.
- Align everything on a grid with generous spacing. Use rounded boxes, pale
  fills with a darker border of the same hue, and a system sans-serif font of
  13 to 16 px.
- Size boxes to their text (about 8 px per character) and keep arrows and their
  labels clear of boxes and other text.
- Draw arrowheads as small polygons, and center text by its `y` position:
  some apps ignore `marker` and `dominant-baseline`.

## Save it

When the user asks to save the session or a diagram as a document, redraw each
SVG as a `mermaid` block in the Markdown file, with the same content and colors
(`classDef`). Do not save or embed the SVG.
