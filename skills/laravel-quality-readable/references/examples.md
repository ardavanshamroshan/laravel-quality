# Three decisions

## Split a crowded query

```php
$orders = Order::query()->where('account_id', $accountId)->with('customer')->latest()->paginate(20);
```

```php
$orders = Order::query()
    ->where('account_id', $accountId)
    ->with('customer')
    ->latest()
    ->paginate(20);
```

The query already loads customers. Keep every call in the same order.

## Keep a small return value

```php
return ['saved' => true];
```

One obvious field gives no reason to expand the array.

## Protect conditional work

```php
if ($order->isPaid() && $order->receipt()->exists()) {
    return $order->receiptUrl();
}
```

Computing a separate receipt flag before the condition would also query unpaid orders. Keep the short circuit. If a list needs fewer queries, investigate its loading strategy as a separate change.
