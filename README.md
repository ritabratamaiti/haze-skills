# Haze skills for coding agents

Haze Skills gives a coding agent a workflow for checking reliability requirements. The agent reads the implementation and writes a small Haze model of the behavior that matters. The checker supplies the verdict; the agent uses it to explain the result or turn a failing sequence into a regression test.

| Skill | What it produces |
|---|---|
| [haze-model](skills/haze-model/SKILL.md) | A `.hz` file with the requirement, event dependencies, and assumptions about rates. |
| [haze-check](skills/haze-check/SKILL.md) | The verdict on that requirement, with the checker's probability bounds or counterexample. |
| [haze-tests](skills/haze-tests/SKILL.md) | An implementation test that replays decisions from the model. |

## Install in a project

Install [Haze v0.1.0](https://haze-lang.pages.dev/docs/installation/) for running the models. From the project where the agent works:

```sh
git clone https://github.com/ritabratamaiti/haze-skills.git
python haze-skills/install.py --project . --client copilot
```

Choose `copilot` for `.github/skills`, `claude` for `.claude/skills`, or `codex` for `.agents/skills`. The installer copies the three `SKILL.md` files into that project's skills directory and preserves local edits. You can also copy the [skill directories](skills) yourself or pin the [v0.1.0 skill release](https://github.com/ritabratamaiti/haze-skills/releases/tag/v0.1.0).

## Check a delivery requirement

A retry helps if the service gets another chance to respond. In the [sample](examples/delivery.hz), each attempt succeeds independently with probability 0.9. Ask the agent to check the 99% delivery target and identify the line that makes the second attempt independent. Haze returns `99/100`. If both attempts instead depend on one connection that is available 90% of the time, the result stays at `9/10`. The implementation tells you which model to use.

[Playground](https://haze-lang.pages.dev/play/) · [Made with Haze](https://haze-lang.pages.dev/made-with-haze/) · [License](LICENSE.md)
