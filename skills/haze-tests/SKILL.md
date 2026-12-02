---
name: haze-tests
description: Translate traces from a finite Haze model into regression tests for the user's own implementation, using its existing test seams.
---

Name random decisions in the model, then add a bounded `#tests` query. For example:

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

Report the probability covered by the selected suite. Only use a statistical test when Haze actually supplies one; keep its sample count and false-alarm assumptions. A trace demonstrates the model. It becomes evidence about the implementation only after the implementation test runs.
