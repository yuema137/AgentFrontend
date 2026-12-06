---
name: human-readme
description: Write or revise human-facing project READMEs and onboarding explanations so newcomers understand the purpose, core idea, one concrete example, and next action. Use for human entry documents, not agent execution contracts or HTML implementation.
---

# Human README

Help a newcomer understand why a project exists, how to think about it, and what to do next. Work from the repository and requested audience; reuse the existing style and choose sensible defaults without a setup questionnaire. This skill works alone. Use natural English by default, follow an explicit language request, and avoid dialect.

Inspect the requested document, nearby audience declarations, authoritative implementation, and relevant examples. Default README files at every directory depth to human entry points, but honor explicit audiences. A user manual or contribution guide can target humans outside a README. Do not reclassify or rewrite unrelated files merely to enforce filenames. Markdown consumed as a runtime prompt or executable input needs functional care beyond prose editing.

Identify the reader's job and assumed knowledge. A scientifically literate newcomer may understand physics but know none of the internal labels or repository history. Lead with the project's purpose and what the reader can learn or do. Explain the system, observable, or central mechanism before component names and acronyms. For a scientific project, distinguish the scientific question from the software mechanism and say what an output establishes.

Give explanations concrete actors and actions: who supplies, chooses, reads, or changes what, and why the result follows. Explain the missing relationship rather than defining every familiar technical noun. Use established professional terms accurately, explain unfamiliar ones when they first matter, and keep terminology consistent. Avoid invented jargon, abstract noun piles, and unnatural phrasing; do not replace useful precision with vague friendliness. Apply the same care in task discussion: briefly explain an unfamiliar term on first use, then reuse it consistently. Avoid repeating definitions the current reader already has; introduce them again for a new reader when needed. Prefer a real input-to-output trace to a decorative analogy; use only the depth the reader's next decision requires.

Use one verified representative example when it makes the mental model concrete: what the reader supplies, what happens, what they receive, and how to interpret it. Explain unfamiliar notation in place. Preserve real ownership and supported routes; do not simplify away a necessary input or decision. Read the optional [small example](references/example.md) only when a starting point would help; adapt it automatically rather than asking the user to fill it in.

Keep a minimum useful first path visible and link deeper methods, setup, operational detail, history, or full inventories using descriptive destinations. A human entry page should explain enough to stand alone without becoming a command dump or wall of links. Do not force fixed headings, word counts, or a new website. Improving the information structure does not authorize a frontend server or unrelated project changes.

Verify claims, commands, outputs, and links against available evidence. Preserve critical scope, uncertainty, scientific limits, license and data-use facts, and citation obligations when simplifying. Do not turn a hypothesis into a result or describe a teaching example as validation of every capability. Keep changing facts in one authoritative place and link or derive secondary views rather than copying counts. When human explanations and agent instructions describe the same task, keep their purpose, inputs, outputs, constraints, and status meanings aligned with the same maintained source. Link exact details; flag conflicts outside the requested edits.

Trace a first visit using only the revised page and its destinations. Can the intended reader explain the purpose, interpret the example, and find a useful next action? Check changed facts and links; run relevant existing checks when needed. Report the improvement and checks actually performed, including material evidence limits. Do not require a full test suite for a small reversible prose edit.
