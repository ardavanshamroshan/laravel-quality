# N · Museum attendance

The desk uses this report during each event. The badge promises the number of people who have entered and are still inside. Entries have unique ticket IDs and the same ticket can enter again after exit. All changes below occur on the same connection. No background projections.

## Admissions/Gate.php

    // enter
    Visit::updateOrCreate(['ticket_id' => $ticket->id], [
        'event_id' => $ticket->event_id, 'entered_at' => now(), 'left_at' => null,
    ]);

    // exit
    Visit::where('ticket_id', $ticket->id)->update(['left_at' => now()]);

## Events/Event.php

    public function tickets(): HasMany { return $this->hasMany(Ticket::class); }
    public function visits(): HasMany { return $this->hasMany(Visit::class); }

## Reports/Desk.php

    return Event::query()->with('hall')->withCount([
        'tickets as occupancy' => fn ($q) => $q->where('paid', true),
    ])->orderBy('id')->paginate(25);

## resources/views/desk.blade.php

    @foreach ($events as $event)
        {{ $event->hall->name }} · Inside now {{ $event->occupancy }}
    @endforeach

## tests/DeskTest.php

    $ticket = Ticket::factory()->paid()->create();
    $gate->enter($ticket);
    $this->assertSame(1, $desk->page()->first()->occupancy);
