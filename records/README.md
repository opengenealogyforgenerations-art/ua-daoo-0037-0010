# Case 40 CSV schema

Case 40 records live under `records/0037_10_0040/`. The `births.csv` file contains birth and baptism entries, and `structure.csv` contains covers, headings, totals and other structural items. Add `marriages.csv` and `deaths.csv` when those sections are transcribed, with schemas based on their source columns. The case uses one ledger at `progress/0037_10_0040_DAOO.csv`.

Use UTF-8, comma separators, and standard CSV quoting. Preserve line breaks within quoted fields and keep columns in header order. Empty fields represent values absent from the source or worksheet. Preserve imported uncertainty markers such as `[reading?]` and `[неразборчиво]`. For new transcriptions, use `[?]` and `[illegible]` as specified in the shared instructions.

## Records

| Column | Meaning |
| --- | --- |
| `record_id` | Unique and stable within the repository. Keep the assigned ID through corrections. |
| `source_id` | Identifier registered in the [source registry](../sources.csv). |
| `row_type` | `birth_baptism` for one event entry, or `structural` for headings, notes, totals and similar material. |
| `frame` | 1-based DjVu image number, bounded by the source's frame count. |
| `archival_leaf` | Leaf or spread citation as recorded in the source or worksheet. |
| `frame_section` | Original worksheet label identifying the section or area of the frame. |
| `transcription` | Text from the worksheet's transcription column, which may supplement the event fields. |
| `notes` | Source, transcription or review observations. |
| `sex` | Original worksheet value, `Ж` or `М` for the imported event entries. |
| `record_number` | Source entry number. Numbering is separate by sex within this register section. |
| `birth_date` | Birth date in the source calendar, stored as supplied in the worksheet. |
| `baptism_date` | Baptism date in the source calendar, stored as supplied in the worksheet. |
| `child_name` | Name in original spelling. |
| `parents_and_religion` | Transcription of the parents and denomination column. |
| `godparents` | Transcription of the godparents column. |
| `officiant` | Transcription of the baptism officiant column. |
| `workbook_row` | Original Excel row number in worksheet `0037_10_0040_DAOO`. Leave empty for entries transcribed directly from scans. |
| `review_status` | Review state defined below. |

The [migration plan](../MIGRATION.md) documents the worksheet column mapping and reconciliation checks.

## Progress

The ledger contains one row per `source_id` and `frame` pair. Its columns are `source_id,frame,status,records_count,review_status,notes`. It counts only `birth_baptism` rows, so a structural-only frame has a count of zero. Use `pending` for an explicitly tracked frame awaiting transcription or import, and `transcribed` once the entries and structural items have been saved and validated. Put continuation details and coverage exceptions in `notes`.

## Review states

- `pending` means visual review is outstanding.
- `ai_reviewed` means an AI compared the transcription with the scan.
- `needs_review` means visual comparison found unresolved readings or other issues.
- `human_verified` means a human confirmed the transcription against the scan.
