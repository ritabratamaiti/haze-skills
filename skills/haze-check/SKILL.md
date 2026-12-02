---
name: haze-check
description: Check a Haze model and explain probabilities, rejected requirements and counterexamples from the actual checker output.
---

Run `haze --json model.hz` or call the local `haze_check` MCP tool with the same model text. Keep stdout even when the CLI exits with status 1: a rejected theorem is a useful result. An unreadable file or unavailable checker is not a verdict.

Read each claim by name. Give the reported `belief` and `plausibility` as fractions when possible. Check `accepted`, not a rounded percentage. A bound on belief is a lower guarantee; plausibility can give an upper bound. These are conditional on the model, not statistical confidence limits.

For a rejected theorem, show the parameter setting, first offending step, and state fields in its counterexample when available. Describe the sequence to the user in the language of their code. Do not remove the theorem, shorten its horizon or weaken its threshold to get a green result. Check alternative assumptions separately.

```haze
system Worker {
  var done : Bool := false
  step { if not done { done := flip(0.9) } }
}
claim delivery_target : Worker |= eventually[2] done with prob >= 0.99
```

This boundary is exact: two independent attempts meet the target with probability `99/100`. A deterministic fixture that always succeeds is not a substitute for checking it.
