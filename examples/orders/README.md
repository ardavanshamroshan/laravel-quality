# One order hides an N+1 query

When a view loops over orders and reads `$order->customer->name`, Eloquent can load one customer at a time. A single order makes lazy and eager loading look identical. A longer list reveals the extra reads.

| Orders | Lazy loading | Eager loading | IDs and names |
| ---: | ---: | ---: | --- |
| 1 | 2 queries | 2 queries | Identical |
| 20 | 21 queries | 2 queries | Identical |

## Run it locally

From the root of the [Laravel Quality repository](../../README.md), use Composer, PHP 8.2+ with PDO SQLite and a compatible Eloquent release. Composer selects the release that fits your PHP version. The example uses an in-memory database with synthetic rows. It never boots a Laravel application.

```bash
cd examples/orders
composer install --no-plugins --no-scripts
php compare.php
```

The [script](compare.php) creates one distinct customer per order. It clears the query log before each read, then counts the queries after the relationship has been accessed. The test constructs the expected ordered pairs independently and checks both result sets against them. Two equally wrong lists fail, even if they agree with each other. A separate assertion checks query growth. The two cases exercise Eloquent's default lazy loading and a query with `with('customer')`.

## Try the review skill

Ask your agent to examine the example before running it.

```text
$laravel-quality-review
In examples/orders/compare.php, trace the reads when $eager is false.
Predict the counts with one order and twenty. What should a regression test
check besides the query count? Do not edit any files.
```

Compare the answer with the output. Different application settings, automatic relationship loading and extra queries in other parts of a page can change the result in a real app.
