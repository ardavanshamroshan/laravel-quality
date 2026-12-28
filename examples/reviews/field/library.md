# O · Library returns

A return closes one loan and earns one loyalty credit at a separate service. The UI resends the same operation on a lost response. The vendor accepts a stable reference and deduplicates awards by it. The queue is external and can reject a push. Nothing else schedules awards. Before the patch the scheduled pump retried pending entries until the vendor confirmed acceptance.

## Loans/ReturnBook.php

    return DB::transaction(function () use ($id) {
        $loan = Loan::lockForUpdate()->findOrFail($id);
        if ($loan->returned_at) {
            return $loan;
        }
        $loan->update(['returned_at' => now()]);

```diff
-       PendingAward::create(['loan_id' => $loan->id]);
+       AwardCredit::dispatch($loan->id)->afterCommit();
```

        return $loan;
    });

## Console/Schedule.php

    Schedule::command('awards:pump')->everyMinute();

## Awards/Pump.php

    foreach (PendingAward::all() as $pending) {
        $this->vendor->award('loan-'.$pending->loan_id);
        $pending->delete();
    }

## Awards/AwardCredit.php

    // Queued job, three tries
    public function handle(Vendor $vendor): void {
        $vendor->award('loan-'.$this->loanId);
    }

## tests/ReturnBookTest.php

```diff
+   Queue::fake();
    $service->close($loan->id);
    $service->close($loan->id);
-   $this->assertDatabaseCount('pending_awards', 1);
+   Queue::assertPushed(AwardCredit::class, 1);
```

The test uses real commits. No test exercises an unavailable queue.
