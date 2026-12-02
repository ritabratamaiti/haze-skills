---
name: haze-model
description: Model a reliability requirement for code the user is developing in Haze. Use for uncertain retries, delivery, independent events or shared dependencies.
---

Start with the exact requirement: what is counted, over how many attempts, and what would count as failure? Read the implementation the user wants to check. Record the source of each rate. If the only known rates are alternatives, use a discrete `param`; don't invent odds for choosing between them.

In Haze v0.1.0, `flip(p)` draws a fresh event when evaluated. Bind a draw with `let` or a state variable to reuse it. Two clients waiting on the same build must see the same build result.

```haze
param ready : Num ~= {0.8: 1, 0.9: 1}
def both_independent() : Bool := if flip(ready) then flip(ready) else false
def both_shared() : Bool := let build := flip(ready) in build and build
#prob both_independent()
#prob both_shared()
```

The two `1` values are possibilities, not a 50/50 prior. Both rates are allowed. Keep counters finite; model only the decisions that affect the requirement. Save the source as `.hz` and use `haze-check`. If deployment and model disagree, report the discrepancy rather than tuning the model until it passes.
