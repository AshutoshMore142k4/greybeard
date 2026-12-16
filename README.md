# LegendStack

**Go deep first. Write less. Prove it. Ship it.**

A single agent skill for software engineering that blends four well-known schools of AI-assisted coding into one workflow:

| Source | What it adds |
|---|---|
| Karpathy-inspired guidelines (Forrest Chang's CLAUDE.md, based on Andrej Karpathy's notes on LLM coding mistakes) | Always-on rules: think first, keep it simple, make surgical diffs, work toward checkable goals |
| Matt Pocock's *Skills For Real Engineers* | Grilling, a shared glossary, vertical slices, TDD, deep modules, feedback loops |
| pstack (Lauren Tan / poteto) | Understand before changing, write less code, a playbook per task type, prove it works, blast radius |
| gstack (Garry Tan) | The sprint order: Think, Plan, Build, Review, Test, Ship, Reflect |

It does not require any of those projects to be installed.

## Install

```bash
npx skills@latest add AshutoshMore142k4/legendstack
```

Or copy it by hand into Claude Code:

```bash
git clone https://github.com/AshutoshMore142k4/legendstack.git
cp -r legendstack/skills/legendstack ~/.claude/skills/
```

## What it does

1. Sorts the task (trivial, bug, feature, refactor, performance, investigation, review, large or vague) and runs only as much process as it needs.
2. **Think:** restates the problem, challenges the framing, grills you one question at a time.
3. **Plan:** reads the existing code first, sketches interfaces from the caller's side, slices the work vertically, gives every step a check.
4. **Build:** red, green, refactor, in small commits.
5. **Review:** reviews its own diff on two axes (spec and standards), including blast radius and slop.
6. **Test and ship:** runs the real artifact, then writes a PR summary with evidence and risk.
7. **Reflect:** suggests what to add to CLAUDE.md or the glossary for next time.

It also has a debugging playbook, safety checks before destructive commands, and a list of habits to stop.

## Credits

Independent blend of publicly shared ideas from
[andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills),
[mattpocock/skills](https://github.com/mattpocock/skills),
[pstack](https://github.com/cursor/plugins/tree/main/pstack) and
[gstack](https://github.com/garrytan/gstack). The wording is original. Not affiliated with any of them.

## License

MIT
