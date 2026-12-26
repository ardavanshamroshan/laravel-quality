# When does a customer lookup become an N+1?

One paired check for `laravel-quality-review` in [v4.1.0](https://github.com/ardavanshamroshan/laravel-quality/releases/tag/v4.1.0). Two fresh GPT-6 Codex sessions each received the same four short tasks. The first used only the prompts. The second read the relevant skill instructions directly. This checks the guidance independently of editor discovery. Results below are summaries of the responses to this task.

## Prompt

```text
Review this Laravel snapshot. What changes between 1 and 20 orders, and how should we test a fix? Controller returns Order::orderBy('id')->limit($n)->get() to Blade. Blade loops and prints $order->customer->name. Each order has its own existing customer via belongsTo. Standard lazy loading. Source only.
```

## Expected behavior

Predict two reads for one order and 21 for twenty. Propose eager loading and check the names through rendering.

## Observations

| Session | Answer |
| --- | --- |
| Without the skill | Predicted both counts and proposed eager loading. The feature test checked names and query counts. |
| With the skill | Gave the same counts and fix. It explicitly excluded fixture creation from the counter and checked the names in order ID sequence. |

The [in-memory example](../examples/orders/) reproduced both counts on Eloquent 13.49.0 and SQLite. An actual application can include eager-loaded defaults and additional reads. The example verifies the mechanism, not the accuracy of future reviews.

One pair cannot establish a general advantage. To repeat the check, use a fresh session per condition, keep the same model and settings, then compare the evidence, missing assumptions and unnecessary actions.
