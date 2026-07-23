# DOCX Rules

Use this file and `assets/templates/nhd-report.dotx` for every NHD Word report, quotation, PI, price list, or other DOCX output. Preserve user-provided content; apply these rules through named Word styles, never by relying on Word's built-in heading styles.

## Required Workflow

1. Copy the template into a working DOCX before opening it with `python-docx`:

   ```bash
   python scripts/prepare_docx_from_template.py \
     --template assets/templates/nhd-report.dotx \
     --output working-report.docx
   ```

2. Apply the named styles below to every heading, body paragraph, caption, table, and footer. Do not use Word's built-in `Title`, `Subtitle`, or `Heading 1`–`Heading 9` styles; they render blue from the Word theme. When migrating a source document, map its `Heading 4` / `Heading 5` to `NHD Heading 4` / `NHD Heading 5` rather than collapsing them into `NHD Heading 3`, so deep outlines keep their level.
3. Render the final DOCX and run `scripts/validate_docx.py` before delivery. A validator failure blocks delivery.

`python-docx` cannot open a true `.dotx` package directly. The preparation step preserves the template's styles, logo, header, footer, and page geometry while making the working file a valid `.docx`.

## Named Style Map

| Style | Font | Size | Color | Weight | Line height | Before / after |
|---|---|---:|---|---:|---:|---:|
| `NHD Report Title` | MiSans VF | 30 pt | `#E1262B` | 700 | 1.15 | 0 / 12 pt |
| `NHD Subtitle` | MiSans VF | 15 pt | `#757575` | 400 | 1.40 | 0 / 20 pt |
| `NHD Heading 1` | MiSans VF | 24 pt | `#0F0F0F` | 700 | 1.25 | 24 / 12 pt |
| `NHD Heading 2` | MiSans VF | 18 pt | `#0F0F0F` | 700 | 1.30 | 20 / 8 pt |
| `NHD Heading 3` | MiSans VF | 15 pt | `#0F0F0F` | 700 | 1.40 | 16 / 6 pt |
| `NHD Heading 4` | MiSans VF | 13 pt | `#0F0F0F` | 700 | 1.40 | 14 / 4 pt |
| `NHD Heading 5` | MiSans VF | 12 pt | `#0F0F0F` | 700 | 1.40 | 12 / 4 pt |
| `Normal` | MiSans VF | 11 pt | `#0F0F0F` | 400 | 1.70 | 0 / 8 pt |
| `NHD Caption` | MiSans VF | 9 pt | `#757575` | 400 | 1.50 | 6 / 10 pt |
| `NHD Footer` | MiSans VF | 8 pt | `#757575` | 400 | 1.40 | 0 / 0 pt |
| `NHD Table` | MiSans VF | inherit | header `#2E2E2E`; body `#0F0F0F` | header 700 | inherit | cell padding 6 pt |

The type sizes above are the current skill defaults derived from the approved type token table. They are not a final A4 type-scale approval. Keep `NHD Report Title` and page geometry under brand-department confirmation before locking a production-wide A4 standard.

## Page Furniture And Tables

- Use A4 portrait. The template's 20 mm vertical and 18 mm horizontal margins are operational defaults, pending brand approval.
- Keep the official logo in the template header. Do not redraw, recolor, stretch, or move it into the body.
- Keep `江苏新宏大集团 | NEW HONGDA` and the `PAGE` field in the footer. Do not substitute manual page numbers.
- Use `NHD Table` for data tables. Mark the first row as a header row, fill every header cell, and do not use a blank first row as spacing.
- Use `#2E2E2E` or `#0F0F0F` for table headers; reserve brand red for identity and short emphasis, never error/destructive meaning.
- Use direct formatting only for documented exceptions. Direct formatting must not override the named style font, size, or color.

## Font Availability

- Install MiSans before final Word rendering. The template declares `MiSans VF`; the font file is bundled at `assets/assets/fonts/MiSans_VF.ttf`.
- The local LibreOffice probe confirms the bundled variable font resolves to MiSans Semibold. Verify variable-weight behavior in the target Microsoft Word version before approving it for production; provide static MiSans faces if Word falls back to a single instance.

## Required Validation

`scripts/validate_docx.py` fails a DOCX when its NHD style fingerprint, template header logo, or footer page field is absent; when any paragraph uses a Word built-in `Title` / `Subtitle` / `Heading 1`–`Heading 9` style (caught by style identity, even when the blue is theme-derived and carries no explicit color); when an NHD heading uses a non-NHD color; when text uses a non-MiSans font; or when a data table has a completely blank first row. It returns a Warning, rather than a failure, when brand red appears in text that also contains `注意`、`风险`、`警告`、`warning`, or `risk`.
