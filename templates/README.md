# Topical map templates

The templates open in any spreadsheet or text editor. Every column has the same name in the three formats, so the file can move between them.

| File | Use it when |
|---|---|
| [`topical-map.xlsx`](topical-map.xlsx) | You prefer a spreadsheet. It has drop-down lists and a guide in English, Portuguese and Spanish |
| [`topical-map.csv`](topical-map.csv) | You want to import into Google Sheets or another tool |
| [`topical-map.json`](topical-map.json) | You will use the validator, an editor with JSON Schema support or an AI agent |
| [`decision-sheet.md`](decision-sheet.md), [`decision-sheet.pt-BR.md`](decision-sheet.pt-BR.md), [`decision-sheet.es.md`](decision-sheet.es.md) | You need to decide one topic with the team |

## From the spreadsheet to the validator

1. Export the sheet `map` as CSV UTF-8.
2. Run `python -m topicalmap convert map.csv -o map.json`.
3. Fill in the `TODO` fields of the header, which the CSV does not carry.
4. Run `python -m topicalmap validate map.json`.

On the next conversions, keep the header with `--header map.json`.
