# Haze skills for coding agents

Give your agent a retry policy and a reliability target. These three skills teach it to write the model, read the checker's answer, and turn a failing run into an implementation test. They target the released [Haze v0.1.0](https://github.com/ritabratamaiti/haze-lang/releases/tag/v0.1.0).

```sh
git clone --branch v0.1.0 https://github.com/ritabratamaiti/haze-skills.git
python haze-skills/install.py --project . --client copilot
```

Choose `copilot` for `.github/skills`, `claude` for `.claude/skills`, or `codex` for `.agents/skills`. The installer copies only these three `SKILL.md` files, changes no global settings, and refuses to replace different content. You can also read or copy the [skill directories](skills) directly. Install [the checker](https://haze-lang.pages.dev/docs/installation/) separately.

Try this in a project you own: **“Model two independent delivery attempts, each with a 90% chance of success. Keep the 99% target in the model. Run Haze and show me the result.”** The [sample](examples/delivery.hz) returns `99/100`. Reusing one shared event instead of making a fresh attempt would give a different answer.

| Skill | When it helps |
|---|---|
| [haze-model](skills/haze-model/SKILL.md) | Translate the implementation and the user's assumptions into a finite model. |
| [haze-check](skills/haze-check/SKILL.md) | Read exact probabilities, bounds and rejected claims without weakening the target. |
| [haze-tests](skills/haze-tests/SKILL.md) | Use the checker's traces to write tests for the modeled code. |

[Playground](https://haze-lang.pages.dev/play/) · [Made with Haze](https://haze-lang.pages.dev/made-with-haze/) · [License](LICENSE.md)
