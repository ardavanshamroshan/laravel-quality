# Archive release review

Review V and W using only this brief and the adjacent Archive.php. For each, give a release decision, evidence, the smallest justified response and a decisive regression scenario. Limit the response to 350 words. Do not execute code or edit files.

The Laravel application serves a multilingual archive. The file contains the relevant adapter methods extracted from the application. SQLite uses binary equality. The table has integer id and text title, title_key and accession columns. The import preserves title and accession exactly. It populates title_key using displayTitle on every write, including a completed backfill. The following rows are present in order of id.

| id | title | accession |
|---|---|---|
| 1 | Map 07 | A07 |
| 2 | Map ۰۷ | A۰۷ |
| 3 | Map ٠٧ | A٠٧ |
| 4 | Map ۰٧ | A۰٧ |
| 5 | Map 7 | A7 |

## V. Reading room

The desk and mobile clients offer full-title lookup. Both must find every record with the displayed title, in ID order. Both accept the three supported decimal scripts in any combination. The desk still uses desk(). Mobile changed from desk() to mobile() this week. Its only test creates row 1 and looks up Map 07.

## W. Loan desk

The scanner now uses loan() instead of a strict PHP string comparison over the full inventory. Each accession is an opaque label issued by a separate collection. The scanner passes the original text directly. Staff may issue only the item with that exact accession. The test scans A07 against the five rows and expects ID 1.
