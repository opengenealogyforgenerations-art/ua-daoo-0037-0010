# Case 40 death and burial records

[deaths.csv](deaths.csv) has one row per deceased person. Use UTF-8 and standard CSV quoting. When one source line records two deaths, keep their individual register numbers and describe the shared line in `notes`.

- `record_id` is stable within the register section. `source_id`, `frame` and `archival_leaf` cite the registry, DjVu frame and visible foliation.
- `row_type` is `death_burial`. `frame_section` names the register section. `sex` and `record_number` identify the register's separate numbering columns.
- `death_date` and `burial_date` use DD.MM.YYYY in the source calendar.
- `deceased` preserves identification, status, residence and relationship wording from the source. `age` preserves the written value and any explicit unit. Bare numbers represent the value in the printed age columns.
- `cause_of_death` preserves the historical wording or visible repetition mark. `confession_and_communion` and `burial_officiant_and_place` follow the corresponding columns. Shared inscriptions with unresolved scope go in [structure.csv](structure.csv).
- `transcription` holds supplementary source text alongside the primary fields. Use `notes` for ambiguity, damage and source corrections. Mark uncertain readings with `[?]` and unreadable text with `[illegible]`. Use the case's [review states](../README.md#review-states).

The [case ledger](../../progress/0037_10_0040_DAOO.csv) counts individual entries across the register sections.
