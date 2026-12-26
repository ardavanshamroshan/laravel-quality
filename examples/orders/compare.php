<?php

declare(strict_types=1);

use Illuminate\Database\Capsule\Manager as Capsule;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Schema\Blueprint;

require __DIR__.'/vendor/autoload.php';

final class Customer extends Model {}

final class Order extends Model
{
    public function customer(): BelongsTo
    {
        return $this->belongsTo(Customer::class);
    }
}

$db = new Capsule();
$db->addConnection(['driver' => 'sqlite', 'database' => ':memory:']);
$db->bootEloquent();
$connection = $db->getConnection();
$schema = $connection->getSchemaBuilder();
$schema->create('customers', static function (Blueprint $table): void {
    $table->id();
    $table->string('name');
});
$schema->create('orders', static function (Blueprint $table): void {
    $table->id();
    $table->unsignedBigInteger('customer_id');
});

foreach (range(1, 20) as $id) {
    $connection->table('customers')->insert(['id' => $id, 'name' => "Customer $id"]);
    $connection->table('orders')->insert(['id' => $id, 'customer_id' => $id]);
}

// Count only the reads for the listing, including access during rendering.
$read = static function (int $limit, bool $eager) use ($connection): array {
    $connection->flushQueryLog();
    $connection->enableQueryLog();
    $query = Order::query()->orderBy('id')->limit($limit);
    if ($eager) {
        $query->with('customer');
    }
    $rows = [];
    foreach ($query->get() as $order) {
        $rows[] = [$order->id, $order->customer->name];
    }
    $connection->disableQueryLog();

    return [$rows, count($connection->getQueryLog())];
};

foreach ([1, 20] as $size) {
    [$before, $lazy] = $read($size, false);
    [$after, $eager] = $read($size, true);
    // Equal results alone would let two identically wrong listings pass.
    $expected = array_map(static fn (int $id): array => [$id, "Customer $id"], range(1, $size));
    if ($before !== $expected || $after !== $expected) {
        throw new RuntimeException("Wrong order IDs, customer names or ordering for $size order(s).");
    }
    if ($lazy !== $size + 1 || $eager !== 2) {
        throw new RuntimeException("Expected ".($size + 1)." lazy and 2 eager reads, got $lazy and $eager.");
    }
    printf("%d order(s) | lazy %d | eager %d | identical rows\n", $size, $lazy, $eager);
}
