---
name: agent-docs
description: Create or revise precise agent-facing documentation, execution contracts, and handoffs with authoritative inputs, outputs, constraints, and meaningful checks. Use for operational reference, not human onboarding or HTML presentation.
---

# Agent Docs

Give the next agent enough exact context to act correctly without bloating the document into a procedural transcript. Infer context from the repository, reuse established formats, and choose sensible defaults. Ask only for genuinely blocking facts. This skill works alone and requires no extra configuration. Use natural English by default, follow an explicit language request, and avoid dialect.

Inspect the request, repository instructions, relevant implementation, existing contracts, and current state. Classify by declared reader and job. README files normally serve humans; other Markdown normally carries agent working detail, but explicit human manuals and contribution guides remain human-facing. Do not rewrite unrelated files to impose this convention. Markdown used as prompts, skills, policies, or runtime input can change system behavior, so assess functional effects rather than treating every edit as cosmetic.

Identify the authoritative source for each fact. Document the goal and scope, required inputs and their forms, outputs and their locations or schemas, and the constraints that make execution valid. Include units, defaults, ownership, and authority boundaries where ambiguity could change the outcome. Distinguish required conditions from useful recommendations and project-local preferences.

Name the component or actor that reads, writes, waits, or decides, and show consequential state changes when the mechanism could otherwise be ambiguous. Define unfamiliar local labels at first use without replacing exact technical distinctions with vague friendly wording. Use established professional terms accurately, explain unfamiliar ones when they first matter, and keep terminology consistent. Avoid invented jargon, abstract noun piles, and unnatural phrasing; do not replace useful precision with vague friendliness.

Explain non-obvious invariants and reasons. Use exact commands, paths, or examples when they reduce uncertainty, but prefer a maintained interface or linked command definition over copied implementation and repeated manuals. Completeness means an agent can make the required decisions, not that every possible detail appears inline. A short handoff may need only the current state, next change, protected invariant, and success check. Read the optional [small execution example](references/example.md) only when useful; adapt it yourself rather than giving the user a form.

Define success with observable checks that distinguish correct execution from a misleading pass. Where meaningful, record known failure evidence, safe recovery, and a stopping condition. Preserve the difference between execution failure, unmet criteria, insufficient evidence, and verified scientific results. A label or display change does not authorize a state transition, resume paused work, approve a claim, or widen the task.

Keep evolving facts authoritative in one place; link shared contracts instead of maintaining competing copies. Separate current guidance from history and mark uncertainty rather than guessing. Preserve rights, provenance, scientific limits, and operational restrictions. Omit private tokens, personal absolute paths, session IDs, and transient process state from reusable guidance. Context-specific paths may be necessary in an actual execution contract; distinguish them from portable instructions.

Trace one realistic task from inputs to outputs using only the document and its linked authority. Check that an unfamiliar agent can identify what to change, what must stay true, and how to verify success. Run checks proportional to the actual change; do not add tests that merely mirror wording. Report changes, evidence, checks performed, and remaining limits without claiming execution you did not perform.
