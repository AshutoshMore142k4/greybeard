<p>
  <a href="https://github.com/AshutoshMore142k4/fourlegends">
    <img alt="FourLegends" src="./assets/banner.svg" width="820">
  </a>
</p>

# FourLegends

[![skills.sh](https://skills.sh/b/AshutoshMore142k4/fourlegends)](https://skills.sh/AshutoshMore142k4/fourlegends)
[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](./LICENSE)
[![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20·%20Codex%20·%20Cursor%20·%20Copilot-555555.svg)](#installation-30-second-setup)

**The engineering instincts of four AI-coding legends, fused into one skill.**

Andrej Karpathy on what LLMs get wrong. Matt Pocock on real engineering with agents. Lauren Tan's pstack on rigour. Garry Tan's gstack on shipping. Each one fixes a different way coding agents fail. FourLegends puts all four into one workflow your agent follows from the first question to the merged PR.

No plugins to chain together, no framework to learn. One `SKILL.md`. It works with any model.

> **Go deep first. Write less. Prove it. Ship it.**

## Installation (30-second setup)

### 1. Get the skill

<details open>
<summary><strong>Any agent</strong> (Claude Code, Codex, Cursor, Copilot, Amp, Cline and 15+ more)</summary>

```bash
npx skills@latest add AshutoshMore142k4/fourlegends
```

To target one agent, add `-a <agent>` (for example `-a claude-code` or `-a cursor`). To update later, run `npx skills@latest update`.

</details>

<details>
<summary><strong>Claude Code</strong> (by hand)</summary>

```bash
git clone https://github.com/AshutoshMore142k4/fourlegends.git
cp -r fourlegends/skills/fourlegends ~/.claude/skills/
```

</details>

### 2. Use it

In Claude Code, run `/fourlegends` before a task. Other agents pick it up automatically when you ask them to build, fix, refactor, review or ship code.

### 3. Bam. Your agent now works like a senior engineer.

## The Four Legends

| Legend | What FourLegends takes from them |
|---|---|
| **Andrej Karpathy**, via Forrest Chang's [andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) | The always-on laws: think before coding, simplicity first, surgical diffs, goal-driven execution |
| **Matt Pocock**, [Skills For Real Engineers](https://github.com/mattpocock/skills) | Grilling, a shared glossary, vertical slices, TDD, deep modules, feedback loops |
| **Lauren Tan (poteto)**, [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Understand before changing, write less code, a playbook per task type, proof, blast radius |
| **Garry Tan**, [gstack](https://github.com/garrytan/gstack) | The sprint order: Think → Plan → Build → Review → Test → Ship → Reflect |

## Why This Skill Exists

Coding agents are fast. They are also confidently wrong, verbose and blind to their own mess. Each legend solved part of that. FourLegends solves it end to end.

### #1: The Agent Built The Wrong Thing

> "No-one knows exactly what they want"
>
> David Thomas & Andrew Hunt, *The Pragmatic Programmer*

**The Problem**: You asked for X. The agent guessed Y, built it, and told you it was done.

**The Fix**: The **THINK** phase. Before any code, the agent restates the problem, challenges the framing and grills you one question at a time, offering its recommended answer each time so you can just say yes. If the codebase can answer the question, it looks it up instead of asking.

### #2: 300 Lines For A 30-Line Problem

> "Perfection is achieved, not when there is nothing more to add, but when there is nothing left to take away."
>
> Antoine de Saint-Exupéry

**The Problem**: Agents add abstractions for one caller, config nobody asked for, and error handling for cases that can't happen. Then they reformat the file next door.

**The Fix**: The **always-on laws**, run on every task, even one-liners. Minimum code. Every changed line traces back to the request. Subtract before you add.

### #3: "It Works." It Doesn't.

> "Program testing can be used to show the presence of bugs, but never to show their absence."
>
> Edsger W. Dijkstra

**The Problem**: The agent says done because it compiles. Or it edits the test until it passes.

**The Fix**: **Red, green, refactor** in thin vertical slices, then **run the real artifact**: hit the endpoint, run the CLI, click through the UI. Every plan step comes with its own check, and the handoff lists what was verified and what wasn't.

### #4: The Fix Broke Something Else

> "Debugging is twice as hard as writing the code in the first place."
>
> Brian Kernighan

**The Problem**: The agent patches the symptom, adds a `sleep`, widens a `try/catch` and moves on. Three other callers still have the bug.

**The Fix**: A **debug playbook** that runs reproduce → isolate → root cause → regression test, followed by a **blast-radius** check that greps every caller before the diff ships.

### #5: We Built A Ball Of Mud

> "The best modules are deep. They allow a lot of functionality to be accessed through a simple interface."
>
> John Ousterhout, *A Philosophy of Software Design*

**The Problem**: Agents speed up coding, so they speed up software entropy too.

**The Fix**: The **PLAN** phase. Read the code paths first. Design interfaces from the caller's side. Build deep modules and model the domain in types, so invalid states can't be represented.

### Summary

Fundamentals matter more with agents, not less. FourLegends turns them into a routine your agent follows on every task, sized to the task: a typo gets the laws, a feature gets the full sprint.

## Reference

Everything lives in one file: [`skills/fourlegends/SKILL.md`](./skills/fourlegends/SKILL.md).

| Section | What it does |
|---|---|
| **0. Always-on laws** | Ten rules that apply to every task, including one-line fixes |
| **1. Route the task** | Sorts the work (trivial, bug, feature, refactor, perf, investigation, review, large) and picks a playbook |
| **2. THINK** | Restate, challenge, grill, agree on shared language |
| **3. PLAN** | Go deep, interface first, deep modules, vertical slices, a check for every step |
| **4. BUILD** | Red, green, refactor, small commits |
| **5. REVIEW** | Paranoid self-review on spec and standards, blast radius, slop |
| **6. TEST & SHIP** | Run the real thing, QA edge cases, handoff summary with evidence and risk |
| **7. Debug playbook** | Reproduce, isolate, root cause, regression test |
| **8. REFLECT** | What to note in the glossary or a check script for next time |
| **Guardrails** | Stays inside the project; stops and asks before anything that can't be undone |

## Proof it works

A recorded run of the Debug playbook on a real bug, with the actual failing and passing test output: [`examples/debug-demo-run.md`](./examples/debug-demo-run.md).

## Credits

An independent blend of ideas that Andrej Karpathy, Forrest Chang, Matt Pocock, Lauren Tan and Garry Tan shared publicly. The wording is original. FourLegends is not affiliated with or endorsed by any of them. Go star their repos.

## License

[MIT](./LICENSE)
