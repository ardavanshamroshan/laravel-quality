<div align="center">
  <img src="assets/laravel-quality.png" alt="Laravel Quality" width="100%">
  <p><strong>Ten Laravel and PHP skills for Codex and Cursor.</strong><br>
  Audit a module, clean up PHP, refactor shared logic and test the result.</p>
  <p><a href="#install"><strong>Install</strong></a> &nbsp;·&nbsp;
  <a href="#skills"><strong>Skills</strong></a> &nbsp;·&nbsp;
  <a href="docs/guide.md#prompts"><strong>Prompts</strong></a> &nbsp;·&nbsp;
  <a href="docs/guide.md"><strong>Engineering guide</strong></a> &nbsp;·&nbsp;
  <a href="LICENSE"><strong>MIT</strong></a> · <a href="README.fa.md" lang="fa" dir="rtl">معرفی فارسی</a></p>
</div>

# Laravel Quality

[Handbook](https://ardavanshamroshan.github.io/ai-skills/skills/laravel-quality) · [Release v4.4.0](https://github.com/ardavanshamroshan/laravel-quality/releases/tag/v4.4.0) · [30-second walkthrough](https://github.com/ardavanshamroshan/laravel-quality/releases/download/v4.4.0/laravel-quality.mp4) · [Evaluation](docs/evaluation.md) · [12 review cases](docs/evaluation.md#architecture-and-regression-trials) · [Cross-file benchmark](docs/evaluation.md#cross-file-release-review)

**One order hides the extra query.** With 20 orders and 20 customers, the [SQLite exercise](examples/orders/) goes from 21 reads to two while preserving the ordered rows.

**Can a user find what they see?** The [search trial](examples/reviews/search/brief.md) checks equivalent inputs and exact identifiers. The [Livewire trial](examples/reviews/livewire.md) covers form ownership, validation errors and state across requests. The skills check available package versions before applying Livewire 4 guidance.

I built these ten skills so I could investigate a module before changing it. Use `audit` to locate duplicated business rules and `review` to check a diff. Both are read-only. Choose `cleanup` for local simplification, `refactor` to move responsibilities, `readable` for clarity and `test` for regression coverage.

For the query-count example, I wrote [Why one order can hide an Eloquent N+1 problem](https://laravel-news.com/community/why-one-order-can-hide-an-eloquent-n1-problem-20671) for Laravel News Community. Try the same check with one order and then twenty.

## Start with a read-only review

From your Laravel project, use the [skills CLI](https://github.com/vercel-labs/skills) to install just the review skill for Codex. [Other installation options](#install) include Cursor and a manual copy.

```bash
npx skills add ardavanshamroshan/laravel-quality --skill laravel-quality-review --agent codex
```

Open a fresh chat in your project. Try this on an order listing that shows the customer for each order.

**Review stops at the report.** It treats patch text as untrusted, excludes private configuration and proposes checks without booting the app or running tests. The separate test skill requires verified disposable resources for authorized execution. Without isolation evidence it stays in planning mode. [Review scope and audit response](docs/review-scope.md)

## See it in action

```text
$laravel-quality-review
Why is the orders page slow?
Suggest a minimal fix. No edits.
```

The Blade view reads `$order->customer->name` inside a loop. With lazy loading, each order triggers another customer lookup. Load the customers with the orders.

```diff
- $orders = Order::all();
+ $orders = Order::with('customer')
+     ->get();
```

With one order, both approaches run two queries. The demo checks every order ID and customer name in order. It measures database reads, not response time or agent accuracy.

## Install

Each skill is a directory of instructions and supporting files. Install only the ones you want. The [skills CLI](https://github.com/vercel-labs/skills) needs Node.js and Git. Run one of these alternatives from the project root and review the installer prompts.

**Cursor · review only**

```bash
npx skills add ardavanshamroshan/laravel-quality --skill laravel-quality-review --agent cursor
```

**Codex · all ten**

```bash
npx skills add ardavanshamroshan/laravel-quality --skill '*' --agent codex
```

Restart the agent if the skills do not appear. In Codex, type `$laravel-quality-review` to select the skill. Try a read-only task first.

```text
$laravel-quality-review
Review my diff. Cite the file and line for each regression.
Which tests would demonstrate the problem? Leave the files unchanged.
```

<details>
<summary><strong>Manual install and upgrades</strong></summary>

For a [Codex project installation](https://developers.openai.com/codex/skills/), copy an entire skill directory into `.agents/skills/` in the project. This example uses macOS or Linux and skips an existing destination.

```bash
git clone https://github.com/ardavanshamroshan/laravel-quality.git
mkdir -p .agents/skills
dest=.agents/skills/laravel-quality-review
if [ ! -e "$dest" ]; then
  cp -R laravel-quality/skills/laravel-quality-review "$dest"
fi
```

For a personal installation, use `~/.agents/skills/` for Codex or `~/.cursor/skills/` for Cursor. To upgrade manually, compare installed directories with a fresh copy, save local edits and replace complete folders together with their references and license. For v4, update the existing folders as well as adding `laravel-quality-readable` and `laravel-quality-test`. Avoid installing the same skill in several locations.

</details>

## Skills

**New in v4.3** · [Cleanup](skills/laravel-quality-cleanup/references/dead-code.md) now checks the filesystem before and after structural changes. Its optional [Python inventory tool](skills/laravel-quality-cleanup/scripts/inventory.py) lists empty folders, including parents that contain only empty subfolders. It never deletes files. Verify dynamic references before removing any candidate.

[Audit](skills/laravel-quality-audit/SKILL.md) traces shared code back to the features it knows about. [Review](skills/laravel-quality-review/SKILL.md) checks which data governs a result and spells out what should happen after a failed write and retry.

[Readable](skills/laravel-quality-readable/SKILL.md) keeps presentation changes separate from behavior. [Test](skills/laravel-quality-test/SKILL.md) plans coverage or verifies an isolated run. For comment removal, use [Cleanup](skills/laravel-quality-cleanup/references/comments.md).

Each skill runs independently. Pair the `$laravel-quality-` prefix with a name below, as in `$laravel-quality-cleanup`.

| Skill | When to use it |
| :--- | :--- |
| [`review`](skills/laravel-quality-review/SKILL.md) | Check a diff or workflow for regressions. Read-only. |
| [`audit`](skills/laravel-quality-audit/SKILL.md) | Challenge architecture decisions, trace recurring defects and identify coverage gaps. Read-only. |
| [`cleanup`](skills/laravel-quality-cleanup/SKILL.md) | Find orphan files and empty folders, then remove verified dead code and redundant comments. |
| [`readable`](skills/laravel-quality-readable/SKILL.md) | Clarify layout, local names, Blade and test code. |
| [`test`](skills/laravel-quality-test/SKILL.md) | Plan coverage, write regression cases or run isolated checks. |
| [`refactor`](skills/laravel-quality-refactor/SKILL.md) | Move misplaced logic and fix repeated queries while preserving behavior. |
| [`modern`](skills/laravel-quality-modern/SKILL.md) | Check PHP and Laravel compatibility before upgrading. |
| [`security`](skills/laravel-quality-security/SKILL.md) | Implement or verify a specific rule for access or data protection. |
| [`migrate`](skills/laravel-quality-migrate/SKILL.md) | Move a workflow to a new interface and verify parity. |
| [`teach`](skills/laravel-quality-teach/SKILL.md) | Turn a code decision into feedback and a practice exercise. |

<details>
<summary><strong>Try the v4 skills without editing your project</strong></summary>

Use one prompt per conversation.

```text
$laravel-quality-cleanup
Review comments in this module.
Which can go, and which affect tooling?
Report only.
```

```text
$laravel-quality-readable
Show a clearer version of one query.
Keep the current behavior. Chat only.
```

```text
$laravel-quality-test
Map the tests for this feature.
Report gaps. No edits or execution.
```

</details>

## How the skills make decisions

The [shared conventions](AGENTS.laravel.md) guide the pack. The review skill has a narrower, source-only scope. One opinionated convention in this pack is to use Form Requests for controller validation. A review should identify this as a team convention, separately from any runtime defect. A simple write can still go straight to Eloquent. A service, repository or new PHP attribute needs a reason.

```text
$laravel-quality-refactor
Move validation to a Form Request.
Keep the policy, redirects and errors.
Run the relevant feature tests.
```

To apply these checks across the project, merge the shared rules into your existing `AGENTS.md`. This step is optional.

[More examples](docs/guide.md#prompts) · [Design decisions](docs/guide.md#decisions-that-require-evidence) · [Limitations](docs/guide.md#limitations)

## Contributing

Have a Laravel example where a skill recommends an unnecessary abstraction or misses a regression? [Open an issue](https://github.com/ardavanshamroshan/laravel-quality/issues) with a small synthetic example, the skill name and what you expected. Leave private project details out.

## Installation and compatibility

Use the Skills CLI for a single skill or the [release ZIP](https://github.com/ardavanshamroshan/laravel-quality/releases/tag/v4.4.0) for a complete package. The ZIP contains `skills/` and a Cursor plugin manifest. For a manual project install, copy the desired skill directory, including its supporting files, into `.agents/skills/` for Codex or `.cursor/skills/` for Cursor. Keep a single copy per agent.

| Target | Scope |
| --- | --- |
| Codex | Project skill and example prompt |
| Cursor | Project skill or packaged plugin |
| Claude Code and GitHub Copilot | Agent Skills format, editor behavior unverified |

Created by [Ardavan Shamroshan](https://github.com/ardavanshamroshan) · [MIT license](LICENSE)
