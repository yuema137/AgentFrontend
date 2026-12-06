# AgentFrontend

English | [简体中文](README.zh-CN.md)

Skills for agents to build clear human-facing interfaces—from READMEs to dashboards.

A technically complete project can still leave people wondering what it does, what a result means, or where to go next. AgentFrontend helps an assistant answer those questions while keeping precise execution detail available to agents.

Three independent skills match three reading situations. Each has a self-contained English and Chinese edition:

- **[human-readme](skills/human-readme/SKILL.md)** explains purpose, builds a mental model, and gives a newcomer one useful next step. [中文版本](skills/human-readme-zh/SKILL.md).
- **[agent-docs](skills/agent-docs/SKILL.md)** records the inputs, outputs, constraints, and checks another agent needs to act correctly. [中文版本](skills/agent-docs-zh/SKILL.md).
- **[human-interface](skills/human-interface/SKILL.md)** organizes HTML views and dashboards around human questions, meaningful states, and usable interactions. [中文版本](skills/human-interface-zh/SKILL.md).

```mermaid
flowchart TD
    A[Who is reading, and what do they need?] --> B[human-readme: human entry]
    A --> C[agent-docs: execution contract]
    A --> D[human-interface: HTML or dashboard]
    B --> E[Check from the reader's perspective]
    C --> E
    D --> E
```

## Use it

Give the assistant the relevant skill file and your request:

> Read `skills/human-readme/SKILL.md`, then improve this project's README for a researcher seeing it for the first time. Use one verified example and make the next step clear.

For Codex, copy the English or `-zh` skill folders you want into your skills directory, usually `~/.codex/skills/`, then ask in plain language or invoke `$human-readme`, `$agent-docs`, or `$human-interface`. Compare an existing folder before replacing it. Other assistants can read the skill files directly or use their own supported installation method.

No configuration, framework, server, or other installed skill is required. The assistant adapts to the existing project; you do not fill in templates. Explicit audiences and your requested scope take priority. Improving a README does not imply building a website. Both editions use natural language, explain unfamiliar professional terms when needed, and avoid dialect.

These original instructions draw on the author's work in SIDERIUS, GonnaGiveYouUp, ALE-Physics, and Plenum. [Experience notes](docs/experience-patterns.md) identify the source revisions, limits, and non-dialect explanation lessons from [DongbeiGPT](https://github.com/yuema137/DongbeiGPT/tree/3f722628c4d91711771ddd46cb1d9e69e9ba9541); using the skills requires no access to those projects.

## License

[MIT](LICENSE).
