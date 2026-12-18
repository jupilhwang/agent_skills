# Preferred slide layouts and writing

Use the common frame and `body_authoring` section of [design-template.yaml](design-template.yaml). Begin with the numbered visual examples below. Match the slide’s information structure to an example, then maintain its region order and hierarchy within the common frame. Short phrases and one idea per bullet are preferred. Avoid copying the examples' crowded density or bright colors; split material across slides if it cannot be read.

- **Three steps:** three equal columns; step label, intended outcome, simple illustration, concise explanation.
- **Flow and comparison:** left-to-right process above a comparison table with common row criteria. Keep both legible; split if necessary.
- **Layered architecture:** vertically stacked roles or layers, with labeled directional connectors; place details or a use case alongside.
- **Complementary approaches:** two parallel panels using matching headings and structure; finish with a short relationship or shared outcome.
- **Before and after:** align the same dimensions across current and future states, then state impact and conclusion.
- **Problem and solution:** pair problems and corresponding remedies row by row, with scope above and value below.

Use neutral cards with fine borders, legible text, and simple monochrome icons. Arrows represent actual sequence or relationships, not decoration. Tables share common comparison criteria and use concise labels with subtle rules. Screenshots retain their proportions and are cropped only when needed to make relevant content legible. Add a short takeaway when it clarifies the message. Reuse the actual master assets from a provided template, rather than recreating logos.

## Layout selection

Choose one primary reading pattern per slide. Keep the common frame across the deck and vary the body when the information changes. A suite of comparable items can use repeated cards. An architecture or sequence needs connected elements, labels, and a clear entry point. For a dense technical topic, separate the overview and its end-to-end example into consecutive slides. Use a short note only when it adds context a reader needs.

| Reader's question | Layout | Show in the slide body |
| --- | --- | --- |
| Where does each system or service run? | Layered architecture or side-by-side boundary boxes | Sources, runtimes, platforms, destinations, ownership, and the key connections |
| What changes from current to target? | Two aligned swimlanes with the same reading direction and comparable stages | Current evidence or assumptions, new steps, existing touchpoints, and prerequisites |
| Where do records go when validation fails? | Process with a decision diamond and labeled branches | Pass, hold or reject, reviewer or owner, and audit or reprocessing outcome where relevant |
| How are records matched across sources? | Multiple sources feeding matching and then approved or review paths | Source IDs, common ID, uncertain matches, approval and history |
| Where did a field or measure come from? | Source-to-destination lineage with a separate metadata or catalog layer | A concrete field example, transforms, outputs, and known gaps |
| What happens by each date? | Milestone timeline with a compact deliverables table when needed | Outcome, owner or decision, and evidence or exit criteria |
| Which option or metric meets the requirement? | Comparison matrix or directly labeled chart | Comparable units and thresholds, source, and decision implication |

## Technical diagrams

- **Architecture.** Start from the reader's use case and draw the smallest complete path from source to consumer. Separate platforms, runtimes, and ownership boundaries with labeled containers or swimlanes. Show workload traffic separately from control traffic, metadata, or audit links where the distinction affects interpretation. If the diagram is conceptual, say so in the caption.
- **Current and target flows.** Reuse the same node order and position for corresponding stages. Use one accent for the proposed change and label the evidence status of the current lane. Label unverified interfaces as requiring confirmation. Use a short strip beneath the lanes for component roles and implementation prerequisites.
- **Data management.** Show where quality rules run, who sees an exception, and where the outcome is recorded. For matching, use concrete example IDs and label them as examples. For lineage, trace a field or measure through transformation to the output; show manual or unverified sections explicitly. Put detailed rules and audit evidence in a companion table when needed.
- **Connectors.** Prefer PowerPoint connectors anchored to shapes when supported. Keep the main flow left to right or top to bottom. Use short straight or elbow connections and keep route labels clear of nodes. Reserve arrowheads for directional relationships. If different line styles carry meaning, add a small legend and assign each style one meaning per diagram. A dashed line may indicate metadata, a dependency, or an unconfirmed interface, depending on the diagram; label it accordingly.
- **Visual assets.** Use a consistent set of simple, monochrome semantic icons for distinct objects such as sources, databases, quality checks, reviewers, and catalogues. Pair icons with text labels. Use product screenshots to demonstrate an actual interface and illustrations or photos to explain concrete context. Identify illustrative images where needed. Keep diagram text, boxes, and connectors editable; use an image asset for photos, screenshots, or icons as the workflow requires. Avoid flattening the full slide into an image.
- **Space and hierarchy.** Let the main visual occupy most of the body if it carries the message. Use aligned anchors, short node labels, consistent gaps, and one restrained accent for the key intervention. When labels wrap awkwardly or connectors cross, simplify into a main path and an adjacent detail panel or split across slides.
- **Review.** Use the thumbnail grid to check deck-level rhythm, then inspect diagram-heavy slides at presentation size. Confirm that every arrow has the intended endpoint, paths and branch labels are legible, icons support the meaning, current and proposed states are identifiable without color, and the visual is clear of the title, logo and footer.

## Numbered layout examples

Open the relevant image and use its composition as the starting point. Match the number and relative size of the main regions, the position of the main diagram, and the placement of any comparison, evidence, or takeaway. Adapt the number of items and the amount of text to the actual content. When a supplied original master or frame applies, place the example's body composition within that frame. The examples guide composition; typography, palette and branding follow [design-template.yaml](design-template.yaml) and the user's directions.

| Reference | Use for | Composition to preserve |
| --- | --- | --- |
| [01 · Three-step approach](examples/layout-01.png) | Adoption sequence, maturity, phased implementation | Three equal columns; stage heading, directional band, small visual, then explanation beneath each step |
| [02 · Platform roles](examples/layout-02.png) | Platform boundaries, integration, complementary capabilities | Full-width system flow on top; aligned role and capability comparison underneath |
| [03 · Layered architecture](examples/layout-03.png) | Architecture and data flow | Vertical stack with labeled connectors on the left; expanded diagrams and use-case details on the right |
| [04 · Complementary approaches](examples/layout-04.png) | Two solution approaches or a capability combination | Symmetric panels with their own heading, flow and supporting points; shared relationship strip at the bottom |
| [05 · Current and target](examples/layout-05.png) | Before/after, current versus target data flow | Matched panels with comparable stages and a visible transition; impact and conclusion below |
| [06 · Problem and solution](examples/layout-06.png) | Gaps, constraints and proposed controls | Input or scope flow at the top; aligned problem and response regions; consolidated takeaway below |
| [07 · Three reasons with evidence](examples/layout-07.png) | Business case, reasons to adopt, strategic value | Three numbered argument columns; each claim has its own diagram, chart or evidence visual |
| [08 · Data management challenges](examples/layout-08.png) | Quality, MDM or governance requirements mapped to capabilities | Row-aligned matrix with task icons, current issue, response and resulting capability |
| [09 · Program and operating model](examples/layout-09.png) | Governance lifecycle, MDM program, operating model | Central lifecycle diagram flanked by practices and enablers; operating outcomes in a bottom strip |

For architecture and data-management decks, a practical mapping is 03 for the architecture overview, 05 for current/target comparison, 02 for platform responsibilities, 08 for controls and evidence, and 09 for the operating lifecycle. Reuse an example when neighboring slides answer the same kind of question. For example, multiple current/target use cases can share 05 so a reader can compare them directly.

Use [source-brand-template.pptx](examples/source-brand-template.pptx) for the original master and `frame-01.png`–`frame-06.png` for frame and hierarchy examples. Use the numbered images for body composition. Preserve the visual arrangement without copying sample claims, screenshots, colors, or crowded text. Use original brand assets only in a relevant, authorized context.
