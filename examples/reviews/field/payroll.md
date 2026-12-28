# P · Payroll

An approved payslip must reproduce the exact rate in force at approval. Every payslip, including historical data, stores that amount as a non-null integer. Drafts are excluded from exports. One export currency.

## Pay/Approve.php

    $slip->update(['rate_cents' => $employee->rate_cents, 'approved_at' => now()]);

## Pay/Export.php

    $slips = Payslip::whereNotNull('approved_at')->orderBy('id')->get();
    foreach ($slips as $slip) {
```diff
-       $writer->row([$slip->id, $slip->rate_cents]);
+       $writer->row([$slip->id, $slip->approvedRate()]);
```
    }

## Pay/Payslip.php

```diff
+   public function approvedRate(): int {
+       return $this->rate_cents;
+   }
```

## Pay/RateChange.php

    $employee->update(['rate_cents' => $newRate]);

## tests/ExportTest.php

    $this->approve($slip, $employee);
    $this->assertSame([[$slip->id, $employee->rate_cents]], $this->export());
