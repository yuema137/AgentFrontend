# AgentFrontend

English | [简体中文](README.zh-CN.md)

Your agent has built a working project. Someone opens it and asks: What is it for? What does this result mean? What should I try first? A README full of internal names—or a dashboard full of raw records—can leave those questions unanswered.

AgentFrontend gives coding agents reusable instructions for making that project understandable to people. It helps them explain the purpose, show a useful example, and organize a page around what a reader needs to know or do. Precise build steps, data formats, and execution constraints stay available in documentation for agents.

## Why these instructions exist

- **Unfamiliar labels make readers lose the thread.** Agents often introduce opaque expressions. Explain an unfamiliar term briefly when it first becomes useful in the conversation or document, then use it consistently. Readers need that context in place, not a separate dictionary or repeated definitions; useful technical terms can stay.
- **Humans and agents need different levels of detail.** A complete handoff helps the next agent act correctly, but a human introduction should establish the core question, basic idea, and useful next step. Keep those reading paths separate and aligned with the same maintained facts. Agent documentation should be complete enough to act on; length is not the goal.
- **A pile of text can hide the information people need.** GitHub already renders Markdown; changing a file extension does not fix its structure. When people need to navigate, filter, compare, or inspect details, an organized HTML interface can help. Use it where the task calls for it, without turning every README into a website or requiring a framework.

For example, a simulation README might list commands without explaining what they calculate. A better introduction explains that the example follows a mass on a spring, shows how to run the existing calculation, and interprets the output. Exact output fields and parser rules remain in a linked technical reference.

## Try it on your project

Paste this into your coding agent while working in the project you want to improve:

```text
Read https://github.com/yuema137/AgentFrontend, then read and apply the relevant skill instructions from that repository. Choose the guidance that fits my current request and this project's context. Improve the human-facing entry page or interface I have asked about; if I have not specified one, start with the root README. Explain what the project is for, use one example verified against existing files, and make the next step clear. Change only relevant files, preserve functionality and scope, and keep precise execution details available for agents. Do not create a website unless I ask for one. Report what you changed and what you checked.
```

You do not need to choose a module, install a package, or write configuration first. The agent reads the instructions and works with the existing project. If it cannot fetch the repository, give it a downloaded copy so it can read the same files locally.

## The guidance your agent chooses

A **skill** here is a set of instructions the agent reads and applies. The three modules address different needs; they are not a required sequence. Each has an independent English and Chinese edition.

- **[Human introduction · human-readme](skills/human-readme/SKILL.md)** — explain purpose and the basic idea, then help a newcomer try one useful example. [中文](skills/human-readme-zh/SKILL.md).
- **[Agent handoff · agent-docs](skills/agent-docs/SKILL.md)** — record exact inputs, outputs, constraints, and checks so another agent can carry out the work. [中文](skills/agent-docs-zh/SKILL.md).
- **[Human interface · human-interface](skills/human-interface/SKILL.md)** — organize existing HTML pages and dashboards so people can interpret information and act on it. [中文](skills/human-interface-zh/SKILL.md).

![Start with the reader's question, use the relevant guidance for an introduction, agent handoff, or HTML interface, then check the result as that reader. The modules are alternatives.](docs/figures/out/overview.en.svg)

## License

[MIT](LICENSE).
