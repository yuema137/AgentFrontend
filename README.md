# AgentFrontend

English | [简体中文](README.zh-CN.md)

You ask a coding agent to build a project, and soon the code runs. When someone else opens it—or you return a week later—the README is often full of internal file names, commands, and flags without saying what the project does. Any web page may dump raw records without showing what matters or what to do next.

AgentFrontend fixes that gap with three writing and page-design guides for your existing agent, requiring no package or service. Once your agent reads the relevant guide, the README explains the purpose, basic idea, and one concrete example, while any HTML page is organized around what readers need to see and do—keeping exact build steps and data formats in agent documentation.

## How to use it

Inside the project you want to improve, send this request to your coding agent:

```text
Read https://github.com/yuema137/AgentFrontend, pick the guide in that repository that fits my request and project, and improve the README or HTML page I asked about (or start with the root README if I did not specify one). Keep existing functionality and scope intact, keep precise technical details available for agents, and do not create a new website unless I explicitly ask for one.
```

Your agent chooses the relevant guide and works with your existing files. If it cannot fetch GitHub links, download this repository and point it to the local folder.

## Three things these guides focus on

- **Explain unfamiliar terms on first use.** Agents often drop in abbreviations or specialist terms that lose readers. These guides have the agent explain an unfamiliar term briefly when it first matters in the same document or conversation and keep wording consistent, preserving useful concepts without awkwardly defining familiar words like agent.
- **Separate human introductions from agent details, and keep them aligned.** Readers first need the purpose, basic idea, and one working example—such as a simulation modeling a mass on a spring and how to run it. Exact inputs, field rules, and checks stay in agent documentation, with both matched to the actual code and files.
- **Use an HTML page when plain text gets in the way.** GitHub renders Markdown cleanly, so most projects need a clear README, not a website or frontend framework. When dense information requires navigation, filtering, comparison, or step-by-step actions, an organized HTML page works far better than a wall of text.

## The three guides

Each guide is a standalone `SKILL.md` file with independent English and Chinese editions; use whichever fits your task.

- **[Human introduction · human-readme](skills/human-readme/SKILL.md)** — write or revise a README covering purpose, basic idea, one example, and the next step. [中文](skills/human-readme-zh/SKILL.md).
- **[Agent documentation · agent-docs](skills/agent-docs/SKILL.md)** — record exact inputs, outputs, requirements, references, and checks for another agent to act on. [中文](skills/agent-docs-zh/SKILL.md).
- **[HTML page · human-interface](skills/human-interface/SKILL.md)** — organize an HTML page around readers' questions, clear status, and practical actions, without turning READMEs into websites. [中文](skills/human-interface-zh/SKILL.md).

![Start with the reader's question, pick the relevant guide for a README, agent docs, or HTML page, and check the result as that reader.](docs/figures/out/overview.en.svg)

## License

[MITNC-1.0](LICENSE).
