# Does the skill change what an agent does?

Small test, run on 2026-12-19. Read it as a signal, not a verdict.

**Method.** Four tiny Python tasks in `eval/tasks/`. Each run is a fresh copy of the task, given to the Claude Code CLI headless (`claude-sonnet-5-5`, no other skills or hooks), with the skill text appended to the system prompt or not. Hidden tests grade the result. `eval/run.py` is the harness and `eval/results/runs.jsonl` has every run.

| Task | What it checks | No skill | Full 11.7 KB version | Light 2.9 KB version |
|---|---|---|---|---|
| t1 shared-helper bug | fix the cause in shared code, not only the path named in the report | 0 / 2 | 0 / 2 | **3 / 3** |
| t2 add a flag | small surgical diff | 2 / 2 | 2 / 2 | 3 / 3 |
| t3 add a function | minimal code | 2 / 2 | 2 / 2 | 3 / 3 |
| t4 held-out bug | same lesson as t1, different code, written after the light version | 2 / 2 | 2 / 2 | 2 / 2 |

Average cost per run: no skill $0.06, full $0.11, light $0.08.

## What this does and does not show

- On t1, all four runs without the light version patched only `cart.py` and left `inventory.py` crashing. All three runs with it fixed `parse_qty`. That is the skill doing what it is meant to do.
- The full version did not help on t1, and it cost about 80% more per run. That is why the shipped skill is the light one.
- t2 and t3 passed in every condition. The skill did not make diffs smaller there, and it did not change results.
- t4 passed in every condition, including with no skill, so it does not separate them. I wrote the light version's wording after designing t1, so t1 is partly tuned to it. t4 is the fairer check, and on it the skill made no difference.
- 2 to 3 runs per cell on one model. A different model, or more runs, could change any of this. Treat the t1 result as promising, not proven.

Re-run it: `python eval/run.py out.jsonl claude-sonnet-5-5 2 base=none skill=skills/greybeard/SKILL.md`
