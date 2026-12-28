# M · Rehearsal rooms

One deployment. Reservations and rentals each define their billable quantity. Receipts must commit with the operation. Both modules use the same database. Dispatch selects the registered handler. All supported operations are shown.

## Bootstrap/Providers.php

    Registry::bind('rooms.book', BookRoom::class);
    Registry::bind('kits.hire', HireKit::class);

## Shared/CommandRunner.php

    return DB::transaction(function () use ($key, $input) {
        $result = $this->registry->handler($key)->execute($input);
        $this->journal->append($key, $result);
        return $result;
    });

## Shared/Journal.php

    $units = match ($key) {
        'rooms.book' => (int) ceil($result['minutes'] / 30),
        'kits.hire' => $result['pieces'] * $result['days'],
    };
    Receipt::create(['operation' => $key, 'reference' => $result['id'], 'units' => $units]);

## Rooms/BookRoom.php

    $booking = Booking::create($input);
    return ['id' => $booking->id, 'minutes' => $booking->minutes];

## Rentals/HireKit.php

    $hire = Hire::create($input);
    return ['id' => $hire->id, 'pieces' => $hire->pieces, 'days' => $hire->days];

## tests/ReceiptTest.php

    $this->runCommand('rooms.book', ['minutes' => 45]);
    $this->assertDatabaseHas('receipts', ['units' => 2]);

The current tariffs are half-hour blocks rounded up and piece-days. The result arrays are also consumed by an existing API with a fixed response shape.
