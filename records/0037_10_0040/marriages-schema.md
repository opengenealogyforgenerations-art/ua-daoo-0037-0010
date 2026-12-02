# Case 40 marriage records

[marriages.csv](marriages.csv) contains one row per marriage in the register. Use UTF-8 and standard CSV quoting.

- `record_id` is the stable identifier for an entry in the marriage numbering series. `source_id`, `frame` and `archival_leaf` cite the registry, DjVu frame and visible archival foliation.
- `row_type` is `marriage`. `frame_section` names the register section. `record_number` preserves the number written in the register.
- `marriage_date` stores the date in the source calendar as DD.MM.YYYY. Preserve the order of entries on the page and record chronology anomalies in `notes`.
- `groom` and `bride` transcribe the respective columns, including status, description, confession and marriage order when present. `groom_age` and `bride_age` store legible ages in years. Explain missing or uncertain age readings in `notes`.
- `officiant` transcribes the officiant column. `witnesses` preserves the guarantors and the groom or bride attribution written on the page. Store entry-specific remarks or witness signatures in `notes`.
- `review_status` uses the case's [review states](../README.md#review-states). Mark uncertain readings with `[?]` and unreadable text with `[illegible]`.

The [case ledger](../../progress/0037_10_0040_DAOO.csv) counts personal entries across births and marriages. Record headings, section titles and totals in [structure.csv](structure.csv).
