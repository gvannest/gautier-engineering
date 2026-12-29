# Diagram selection

Choose by the information to communicate, not by visual novelty.

In a Markdown file, Mermaid must support the type where the file is read. When unsure,
use the closest common type (flowchart, sequence, state, ER, Gantt) that keeps the meaning.

## Processes, interactions, and behaviour

| Type | Use to show | Avoid when / prefer instead |
|---|---|---|
| Flowchart | Steps, decisions, branches, dependencies, data flow. | Call order: sequence. Entity lifecycle: state. |
| Swimlanes | Process steps grouped by owner; handoffs. | Ownership adds little; use flowchart. Precise exchanges: sequence. |
| Sequence | Participants, ordered messages, responses, retries, alternatives. | Static topology or all lifecycle rules matter most. |
| State | States of an entity, events, allowed transitions. | Nodes are tasks or services, rather than states. |
| Event modeling | Commands, events, read models, UI, information changing over time. | Only API call order is needed; use sequence. |
| Use case | Actors and their goals within a system boundary. | Execution steps, screen navigation, or implementation matter. |
| User journey | Experience across stages, participants, satisfaction. | Precise execution logic or technical interactions matter. |

## Structure, architecture, and relationships

| Type | Use to show | Avoid when / prefer instead |
|---|---|---|
| Class | Types, attributes, operations, inheritance, composition. | Data cardinality: ER. Service topology: architecture view. |
| Entity relationship | Entities, attributes, relationship cardinalities. | Behaviour, calls, or data movement is the question. |
| C4 | System context, containers, components, dynamic or deployment views. | Mixed abstraction levels obscure the question. |
| Architecture | Infrastructure resources, services, groups, connections. | Business logic or interaction order is the question. |
| Block | Components whose deliberate spatial arrangement aids explanation. | Automatic flowchart layout suffices or time is central. |
| Mindmap | Ideas branching from a central topic; conceptual decomposition. | Many cross-links or precisely typed relations are needed. |
| TreeView | Rooted hierarchies such as folders or nested structures. | Multiple parents or many cross-links require a graph. |
| Packet | Bit positions and field widths in a binary packet or header. | Network topology or packet travel is the subject. |

A flowchart with explicit system boundaries can express a C4 view.

## Planning, work, and traceability

| Type | Use to show | Avoid when / prefer instead |
|---|---|---|
| Gantt | Tasks, durations, overlap, dependencies, milestones. | Speculative dates mislead; simple events need a timeline. |
| Timeline | Events and milestones in chronological periods. | Duration, overlap, or scheduling dependencies matter. |
| Kanban | Work items grouped by status. | A live tracker with assignments and automation is needed. |
| Git graph | Commits, branches, merges, branching strategies. | General task dependencies or non-Git chronology is needed. |
| Requirement | Requirements, derivation, satisfaction, verification. | A checklist or traceability table is clearer. |

Use Git tooling for authoritative repository history; a hand-authored Git graph is an explanatory view.

## Numbers, proportions, and comparisons

| Type | Use to show | Avoid when / prefer instead |
|---|---|---|
| XY chart | Bar comparisons and line trends. | Statistical graphics, uncertainty, or rich interaction is needed. |
| Pie | A few categories making up one meaningful whole. | Overlap, negative values, many slices, small differences: use bars. |
| Sankey | Quantified flows between stages; width encodes amount. | Edges mean dependencies or quantities are unknown. |
| Treemap | Hierarchical parts of a whole; area encodes size. | Precise comparison of similar values matters most. |
| Radar | A few profiles across consistently scaled dimensions. | Incomparable scales, many profiles, exact ranking: table or bars. |
| Quadrant | Options positioned on two meaningful dimensions. | Two dimensions oversimplify or estimates look like measured facts. |
| Venn | Membership and intersections among a few sets. | Many sets or precise quantitative comparison is needed. |

Keep units, reporting periods, denominators, and scales explicit when they affect interpretation.
Sequence diagram spacing is not a measured time scale. Radar polygon area is not a reliable overall score.
For demanding analytical charts, use a plotting tool instead of a diagram.

## Analysis and strategy

| Type | Use to show | Avoid when / prefer instead |
|---|---|---|
| Ishikawa / fishbone | Categories of possible causes contributing to a problem. | Proven causation or an incident sequence is required. |
| Wardley map | Value chains, user visibility, component evolution. | Only topology matters or evolution positions lack justification. |
| Cynefin | Causal contexts and suitable decision approaches. | Numerical ranking, process logic, or generic XY comparison is needed. |

A fishbone organizes causal hypotheses; it does not establish their truth.
Wardley maps support strategy such as build/buy decisions. Cynefin supports choosing how to approach different kinds of situations.
