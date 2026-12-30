<?php

declare(strict_types=1);

final readonly class Archive
{
    public function __construct(private PDO $database) {}

    public static function displayTitle(string $value): string
    {
        return strtr($value, array_combine(
            mb_str_split('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩'),
            str_split('01234567890123456789'),
        ));
    }

    /** @return list<int> */
    public function desk(string $input): array
    {
        $statement = $this->database->prepare('SELECT id FROM items WHERE title_key = ? ORDER BY id');
        $statement->execute([self::displayTitle($input)]);

        return $statement->fetchAll(PDO::FETCH_COLUMN);
    }

    /** @return list<int> */
    public function mobile(string $input): array
    {
        $statement = $this->database->prepare('SELECT id FROM items WHERE title = ? ORDER BY id');
        $statement->execute([self::displayTitle($input)]);

        return $statement->fetchAll(PDO::FETCH_COLUMN);
    }

    /** @return list<int> */
    public function loan(string $label): array
    {
        $statement = $this->database->prepare('SELECT id FROM items WHERE accession = ? ORDER BY id');
        $statement->execute([$label]);

        return $statement->fetchAll(PDO::FETCH_COLUMN);
    }
}
