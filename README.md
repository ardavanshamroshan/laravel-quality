<div align="center">
  <img src="assets/laravel-quality.png" alt="Laravel Quality" width="100%">
  <p><strong>Eight AI skills for Laravel and PHP.</strong><br>
  Review, refactor and modernize Laravel apps in their existing architecture.</p>
  <p><a href="#install"><strong>Install</strong></a> &nbsp;·&nbsp;
  <a href="#skills"><strong>Skills</strong></a> &nbsp;·&nbsp;
  <a href="docs/guide.md#prompts"><strong>Prompts</strong></a> &nbsp;·&nbsp;
  <a href="docs/guide.md"><strong>Engineering guide</strong></a></p>
</div>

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

**21 queries → 2** for 20 orders in an isolated Laravel 12.4.1 test with SQLite. The order IDs and customer names stayed identical. With one order, both versions ran two queries.

## Install

**Codex · macOS and Linux** · For a first install, clone the repository and copy the skills.

```bash
git clone https://github.com/ardavanshamroshan/laravel-quality.git
cd laravel-quality
dest="$HOME/.codex/skills"
mkdir -p "$dest"
cp -Rn skills/laravel-quality-* "$dest/"
```

Start a fresh chat in your Laravel project and try a read-only review.

```text
$laravel-quality-review
Review my diff. Cite files and lines.
Which tests are missing?
```

<details>
<summary><strong>Cursor, project installs and upgrades</strong></summary>

Run these alternatives from the cloned repository. Choose one destination.

**Cursor** · Install all eight skills for your account.

```bash
mkdir -p "$HOME/.cursor/skills"
cp -Rn skills/laravel-quality-* "$HOME/.cursor/skills/"
```

**One project** · Set the path to your Laravel application.

```bash
project="/path/to/your/laravel-app"
mkdir -p "$project/.agents/skills"
cp -Rn skills/laravel-quality-* "$project/.agents/skills/"
```

**One skill** · Replace the wildcard with a directory such as `skills/laravel-quality-review`. Copy the entire directory to include its references.

**Upgrades** · The commands skip existing files. Compare your installed directories with the new copies and preserve local edits before replacing them. If you have v2, update the seven existing skills and add `laravel-quality-security`.

</details>

## Skills

Each skill runs independently. Pair the `$laravel-quality-` prefix with a name below, as in `$laravel-quality-cleanup`.

| Skill | When to use it |
| :--- | :--- |
| [`review`](skills/laravel-quality-review/SKILL.md) | Check a diff or workflow for regressions. Read-only. |
| [`audit`](skills/laravel-quality-audit/SKILL.md) | Find recurring problems across a module or app. Read-only. |
| [`cleanup`](skills/laravel-quality-cleanup/SKILL.md) | Remove proven dead code and simplify local logic. |
| [`refactor`](skills/laravel-quality-refactor/SKILL.md) | Move misplaced logic and fix repeated queries while preserving behavior. |
| [`modern`](skills/laravel-quality-modern/SKILL.md) | Check PHP and Laravel compatibility before upgrading. |
| [`security`](skills/laravel-quality-security/SKILL.md) | Implement or verify a specific rule for access or data protection. |
| [`migrate`](skills/laravel-quality-migrate/SKILL.md) | Move a workflow to a new interface and verify parity. |
| [`teach`](skills/laravel-quality-teach/SKILL.md) | Turn a code decision into feedback and a practice exercise. |

## How the skills make decisions

Every skill follows the [shared rules](AGENTS.laravel.md). For example, a controller that validates input should use a Form Request. A simple write can still go straight to Eloquent. A service, repository or new PHP attribute needs a reason.

```text
$laravel-quality-refactor
Move validation to a Form Request.
Keep the policy, redirects and errors.
Run the relevant feature tests.
```

To apply these checks across the project, merge the shared rules into your existing `AGENTS.md`. This step is optional.

[More examples](docs/guide.md#prompts) · [Design decisions](docs/guide.md#decisions-that-require-evidence) · [Limitations](docs/guide.md#limitations)
