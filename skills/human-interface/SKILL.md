---
name: human-interface
description: Design or revise human-facing HTML views and dashboards around readers' questions, meaningful content and status, progressive disclosure, and usable interactions. Use for interface information architecture and implementation, not automatic conversion of every README into a website.
---

# Human Interface

Make human-facing information easy to locate, interpret, and act on. Treat HTML as communication and interaction rather than a dump of records or logs. Work from the existing project and explicit request; reuse its stack and style, choose sensible defaults, and ask only for blocking facts. This skill works alone. Use natural English by default, follow an explicit language request, and avoid dialect.

Inspect the actual content, source records, current interface, audience declarations, and requested scope. Identify the reader's first question and next useful action. A scientific catalog, run dashboard, and research graph serve different decisions. Follow those decisions when choosing hierarchy, grouping, labels, ordering, and controls. Use representative real content before polishing visual style. Do not introduce a framework, server, or site conversion merely because the source is Markdown.

Calibrate explanation to what the reader already knows and what remains unclear. Name concrete actors and observable changes when explaining an interaction; a familiar term may still hide the relationship the reader needs. Use a small real before/after trace when that clarifies the decision, without forcing a tutorial into every view.

Lead with meaning: a useful title, purpose, finding or state, relevant limit, and next action. Explain unfamiliar notation and internal names where encountered. Use established professional terms accurately, explain unfamiliar ones when they first matter, and keep terminology consistent. Avoid invented jargon, abstract noun piles, and unnatural phrasing; do not replace useful precision with vague friendliness. Make counts interpretable with labels and scope or denominators where needed. Put exact sources, methods, raw records, history, diagnostics, and administrative controls in clearly labeled secondary views when appropriate. A debugging interface can legitimately prioritize diagnostics. Do not hide a limitation that changes the meaning of the main claim.

Preserve canonical identity and truth while simplifying display. Visual grouping does not create a scientific dependency or conclusion; translated labels do not alter source records. Link or derive views from maintained records rather than duplicating changing facts. Keep readers oriented with a path to a parent, overview, or source. If dense overview and readable detail require separate modes, make that tradeoff understandable instead of shrinking everything.

Give status words precise authority. Distinguish observation time, process state, validation, and scientific outcome. Queued need not mean failed; incomplete need not mean incorrect; a role or type does not imply success. A failed refresh or stale observation does not prove an operation stopped. Show freshness and uncertainty where they affect interpretation; do not invent live telemetry, timestamps, progress, or backend capabilities. Preserve pause, approval, and execution boundaries when changing presentation.

Use relevant empty, partial, loading, stale, and error states, with clear next actions. Retain context across refreshes where feasible and reject obsolete cross-context updates in interfaces that actually fetch data. Pair color with text or another perceivable cue and use consistent symbols with a compact legend when needed. Essential content should remain understandable without animation; motion can be optional enhancement. Read the optional [small layout example](references/example.md) when useful, adapting it yourself.

Use semantic structure, descriptive controls, keyboard access, visible focus, suitable contrast, and text alternatives. Check real long labels, narrow screens, and relevant states. For changed interactive views, verify the user's next action after asynchronous layout or resize settles, not just the first click or screenshot. Test embedding, zoom, expansion, or fullscreen only when relevant. Report what changed and checks actually performed, distinguishing observations from source-level concerns and unverified reports.
