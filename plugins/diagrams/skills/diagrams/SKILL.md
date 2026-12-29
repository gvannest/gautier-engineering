---
name: diagrams
description: Use when explaining how something works, or when the user asks to create, edit, review or choose a diagram, or to visualize a process, system, architecture, lifecycle, data model, timeline or comparison.
---

# Diagrams

This skill decides what to draw. The app you run in decides how to show it.

An explanation of calls, steps, states or structure needs a diagram, even when
the user does not ask for one: do not put it in a table instead. A short fact
needs neither, just a sentence.

## Choose the type

Start from the question the reader needs answered:

| The reader asks | Use | It must show |
|---|---|---|
| Who calls whom, in what order? | Sequence | Every participant, the messages in order, the responses, the failure path if it matters |
| What are the steps, decisions or data flows? | Flowchart | Start and end, a label on every branch of a decision |
| What are the parts and boundaries of the system? | Flowchart with group frames | A frame per boundary, what each arrow carries |
| What is the life of one thing (order, subscription, ticket): its states and what changes them? | State | Initial and final states, the event on every transition |
| How is the data related? | ER | Keys, the attributes that matter, the cardinality of every relation |
| Who owns each step? | Swimlanes | One lane per owner, the handoffs between lanes |
| What happens when? | Gantt with durations, timeline without | The time scale, milestones, dependencies for a Gantt |
| How do the options compare? | Markdown table, no diagram | The same criteria for every option |

If none fits, read [the selection catalog](references/diagram-selection.md).

## Draw it

- Answer one question per diagram; split separate questions into several.
- Use short labels. Add only the text needed to understand the diagram.
- Color by role, such as own system, external service or data store: same role,
  same color, four colors at most, explained in a small legend. With a single
  role, use one color and no legend. Keep group frames neutral.
- For a proposed change, color by new, updated and unchanged instead.
- Without color, tell roles apart by label or shape, and skip the legend.
- For a real system, check the code or docs first. Never invent a component.
- Keep it readable in light and dark mode, with text inside its box and arrows
  and their labels clear of everything else.

## Show it

- In a chat reply: use the app's own way of showing visuals, as its
  instructions and tools describe it. If it has none, draw in plain text with
  box characters, in a fenced block under 90 columns wide. Write Mermaid only
  if the app renders it: elsewhere it stays code.
- In a Markdown file: always write a `mermaid` block, with colors as `classDef`
  where the type supports it. When saving a diagram already shown in the chat,
  redraw it that way with the same content.

Use another format only if the user asks for it. Keep working files out of the
project.
