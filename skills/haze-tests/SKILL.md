---
name: haze-tests
description: Translate traces from a finite Haze model into regression tests for the user's own implementation, using its existing test seams.
---

Use this skill to turn one history from a Haze model into an executable regression test. Identify where the implementation receives a network response, clock value, or random choice, so the test can supply those inputs. Name the decisions in the model, then add a bounded `#tests` query:

```haze
system Job {
  var done : Bool := false
  step {
    if not done {
      let completed := flip(0.9)
      done := completed
    }
  }
}
#tests[3] Job |= eventually[2] done
```

Run `haze --json` on that file. For a useful returned run, map each `steps[].choices` entry to an existing fake or dependency in the implementation tests. Assert the visible outcome, not a copy of the model's internal state. In this example, a fake can fail the first attempt and complete the second; the test should see one completed job.

Report the modeled probability covered by the selected suite and the observed result from running the implementation test. For a statistical test, use only a plan the checker emitted and keep its sample count and false-alarm assumptions.
