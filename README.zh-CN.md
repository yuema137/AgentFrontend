# AgentFrontend

[English](README.md) | 简体中文

让智能体写出人能看懂、用得顺手的界面，从 README 到仪表盘。

项目即使功能齐全，新读者也可能不知道它解决什么问题、结果说明了什么，以及下一步该做什么。AgentFrontend 帮助智能体围绕这些问题组织内容，同时把执行任务所需的精确说明留给其他智能体。

三个模块分别处理三类任务，中英文版本均可独立使用：

- **[human-readme-zh](skills/human-readme-zh/SKILL.md)**：说明项目用途和基本思路，用一个具体例子带读者入门。
- **[agent-docs-zh](skills/agent-docs-zh/SKILL.md)**：写清输入、输出、约束和检查方法，让其他智能体能够准确执行任务。
- **[human-interface-zh](skills/human-interface-zh/SKILL.md)**：组织 HTML 页面和仪表盘，让人能找到信息、理解状态并完成操作。

```mermaid
flowchart TD
    A[谁来读，需要解决什么问题？] --> B[human-readme-zh：项目入门]
    A --> C[agent-docs-zh：任务执行说明]
    A --> D[human-interface-zh：HTML 页面或仪表盘]
    B --> E[站在读者角度检查结果]
    C --> E
    D --> E
```

## 怎么用

把对应的技能文件和需求交给智能体即可：

> 阅读 `skills/human-readme-zh/SKILL.md`，然后修改这个项目的 README。读者是第一次接触项目的研究者，请解释项目要解决什么问题，使用一个核实过的例子，并说明下一步可以做什么。

在 Codex 中，也可以把需要的技能文件夹完整复制到技能目录，通常是 `~/.codex/skills/`，然后直接提出需求，或使用 `$human-readme-zh`、`$agent-docs-zh`、`$human-interface-zh` 调用。若已有同名文件夹，先比较内容再决定是否替换。其他智能体可以直接读取技能文件，也可以使用各自支持的安装方式。英文版本使用不带 `-zh` 的文件夹和调用名称。

无需填写模板、编写配置或安装框架、服务器及其他技能。智能体会根据现有项目自行调整。项目明确指定的读者和你的任务范围优先；修改 README 并不意味着要另建网站。两种语言都要求表达自然、术语准确，不使用方言。

这些原创说明来自作者在 SIDERIUS、GonnaGiveYouUp、ALE-Physics 和 Plenum 中的实践。[经验记录](docs/experience-patterns.md)列出了具体版本、适用边界，以及从 [DongbeiGPT](https://github.com/yuema137/DongbeiGPT/tree/3f722628c4d91711771ddd46cb1d9e69e9ba9541) 中参考的通用解释方法。使用本项目不需要访问这些来源。

## 许可

[MIT](LICENSE)。
