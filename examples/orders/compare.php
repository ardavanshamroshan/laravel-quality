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
    if (count($before) !== $size || $before !== $after || $lazy !== $size + 1 || $eager !== 2) {
        throw new RuntimeException("Unexpected rows or query counts for $size order(s).");
    }
    printf("%d order(s) | lazy %d | eager %d | identical rows\n", $size, $lazy, $eager);
}
