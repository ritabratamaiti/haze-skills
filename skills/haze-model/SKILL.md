---
name: haze-model
description: Model a reliability requirement for code the user is developing in Haze. Use for uncertain retries, delivery, independent events or shared dependencies.
---

Use this skill to turn a requirement from the implementation into an executable `.hz` file. Identify what the code counts, over how many attempts, and which state would violate the requirement. Record the source of each rate. Use a discrete `param` for candidate rates supported by the evidence; use a random draw over rates only when their probabilities are known.

In Haze v0.1.0, `flip(p)` draws a fresh event when evaluated. Bind a draw with `let` or a state variable to reuse it. Two clients waiting on the same build must see the same build result.

```haze
param ready : Num ~= {0.8: 1, 0.9: 1}
def both_independent() : Bool := if flip(ready) then flip(ready) else false
def both_shared() : Bool := let build := flip(ready) in build and build
#prob both_independent()
#prob both_shared()
```

Both rates have full support, so Haze checks each one. The example assigns no odds to choosing a rate. Keep counters finite and model the decisions that affect the requirement. Save the source as `.hz` and use `haze-check`. If deployment and model disagree, identify the mismatched rule or assumption and report it.
