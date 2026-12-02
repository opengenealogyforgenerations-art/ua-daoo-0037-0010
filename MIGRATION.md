# Case 40 workbook migration plan

## Scope and baseline

The baseline below describes the initial import. The current records are grouped in the [case directory](records/0037_10_0040/), as documented in the [case schema](records/README.md).

The worksheet `0037_10_0040_DAOO` in `Metricheskaya_kniga_1873 (1).xlsx` contains 13 columns and 170 nonempty data rows across frames 1–36. There are 126 birth and baptism entries and 44 structural or other rows. The sheet has nine multiline data rows, no formulas, and no merged ranges. Its filter spans A1:M171. The case worksheet gives 1882. The remaining worksheets are outside this migration.

The existing CSV covers workbook rows 2–20 and frames 1–4. It has 11 event entries and eight structural items. The remaining workbook baseline is 151 rows, including 115 event entries and 36 other rows, across frames 5–36.

## Field mapping

| Worksheet column | CSV field |
| --- | --- |
| A | `frame` |
| B | `archival_leaf` |
| C | `frame_section` |
| D | `transcription` |
| E | `notes` |
| F | `sex` |
| G | `record_number` |
| H | `birth_date` |
| I | `baptism_date` |
| J | `child_name` |
| K | `parents_and_religion` |
| L | `godparents` |
| M | `officiant` |

## Import and validation

1. Preserve the workbook untouched and map raw values by cell coordinates. Keep blank fields, historical spelling, multiline text, original date strings and uncertainty markers. Keep the workbook as the reference for formatting and the worksheet filter.
2. Store the source ID, workbook row number, stable record ID, row type and review status with each row. Preserve headings, notes and totals as structural rows. Keep numbering by sex within the source register section and check for collisions before assigning IDs.
3. Reconcile rows 2–20 against the existing CSV before appending rows 21–171. Preserve existing IDs and compare any differing values explicitly. Keep imported rows pending visual review and retain the recorded status of rows already checked.
4. Round-trip the resulting UTF-8 CSV and compare all 13 mapped values against the worksheet. Verify row counts by frame and type, source IDs, unique record IDs, date formats and frame bounds. Record exceptions without replacing ambiguous values by inference. Reconcile the progress CSV separately and keep the first frame pending visual review explicit.
