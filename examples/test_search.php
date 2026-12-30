<?php

declare(strict_types=1);

require __DIR__.'/reviews/search/Archive.php';

function expectIds(string $case, array $expected, array $actual): void
{
    if ($expected !== $actual) {
        throw new RuntimeException($case.' returned '.json_encode($actual).', expected '.json_encode($expected));
    }
}

$database = new PDO('sqlite::memory:');
$database->exec('CREATE TABLE items (id INTEGER PRIMARY KEY, title TEXT, title_key TEXT, accession TEXT)');
$insert = $database->prepare('INSERT INTO items VALUES (?, ?, ?, ?)');
$labels = [1 => '07', 2 => '۰۷', 3 => '٠٧', 4 => '۰٧', 5 => '7'];

foreach ($labels as $id => $label) {
    $title = 'Map '.$label;
    $insert->execute([$id, $title, Archive::displayTitle($title), 'A'.$label]);
}

$archive = new Archive($database);
foreach (['0', '۰', '٠'] as $zero) {
    foreach (['7', '۷', '٧'] as $seven) {
        $title = 'Map '.$zero.$seven;
        expectIds('Desk '.$title, [1, 2, 3, 4], $archive->desk($title));
        expectIds('Intentional mobile regression '.$title, [1], $archive->mobile($title));
    }
}

expectIds('Leading zero', [5], $archive->desk('Map 7'));
expectIds('Mobile leading zero', [5], $archive->mobile('Map 7'));

foreach ($labels as $id => $label) {
    expectIds('Accession A'.$label, [$id], $archive->loan('A'.$label));
}

expectIds('Unissued label', [], $archive->loan('A0۷'));

echo "Reproduced the mobile omission for all nine title variants. Exact accession checks passed.\n";
