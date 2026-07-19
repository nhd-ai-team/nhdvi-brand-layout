# Application Patterns

Use this file for scene-specific layouts and modules.

## Social And Video

- Build both horizontal 16:9 and vertical 9:16 templates when producing reusable video/social material.
- Video end cards:
  - Horizontal canvas: `1920 x 1080`.
  - Vertical canvas: `1080 x 1920`.
  - Logo height = mini unit x 3.
  - Keep slogan and logo vertically centered.
  - Red background uses white logo; white background uses brand-red logo.
  - Factory photo background must be darkened or blurred; source example uses about 40% brightness plus same-color translucent mask.
- Vertical video must reserve bottom safe area for subtitles and platform controls.
- Captions, stickers, and overlay text use MiSans VF. Brand red may emphasize keywords but not warning/error states.

## Official Account And Website

| Output | Size / Ratio | Rule |
|---|---|---|
| Social account logo mark | Horizontal 3:4 image corner mark | Fix inside safe area; do not cover product/person/key information. |
| Company news cover | `2560 x 1918` | Check title, logo, crop, and image focus in the unified crop area. |
| SEO article banner | `1567 x 259` | Keep title short; align logo and title to grid; avoid dense information. |
| Official account article | Platform-specific | Standardize title, divider, quote, image caption, and closing brand information. |
| Official account cover | Platform-specific | Use consistent title zone, corner mark, and image treatment across a series. |

## Sales Documents

Use A4 and 8-column grid unless the user gives another approved template.

Required modules:

- Header: document title/number on the left; logo on the right.
- Parties: customer information and New Hongda company information.
- Detail table: item, model, specification, quantity, unit price, amount, remarks as needed.
- Totals: subtotal, discount, tax, freight, total, currency.
- Terms: payment, delivery, validity, warranty, notes.
- Bank information: fixed block for PI or payment-related files.
- Seal/signature zone: reserved whitespace; do not overlap tables or body text.
- Footer: page number and document metadata.

Table rules:

- Reduce border noise.
- Use brand red or dark neutral for table header, not random highlight colors.
- Align model, quantity, unit, price, and amount by column.
- Use tabular numerals where possible.
- Never place the official seal as decoration; only use it in the designated seal module.

## AI Tools, Dashboards, And Web UI

- Internal tools may be denser, but must still use MiSans VF, brand red, neutral gray, functional status colors, and clear contrast.
- Do not introduce blue as the main brand color; info blue is for system/help states only.
- Use brand red for current navigation, primary action, selected state, and key data only.
- Use error red for destructive/error states, with icon or text.
- Tables prioritize scanability: aligned numbers, subtle borders, sticky headers when useful, and restrained color.
- Navigation should be quiet and work-focused; avoid marketing-style oversized hero layouts for operational tools.

## Office, PPT, PDF, HTML

- External-facing documents use full brand header/footer and stricter logo placement.
- Internal documents may be simpler but should keep typography, color, tables, and headings consistent.
- Presentations should standardize cover, section page, data page, case page, conclusion page, and ending page.
- PDF/HTML reports should standardize title page, headings, tables, numbered lists, figure captions, and page metadata.
- Email templates should keep title and key point hierarchy clear; external emails use formal signature and company information.

## Word And DOCX

Read `docx-rules.md` instead of applying the generic office rules above. Every DOCX output starts from the NHD template and uses named Word styles, including the cover, headings, body, table, header, footer, and page field.

## Offline And Physical Applications

Current source material defines scope but not final templates. Treat the following as categories needing supplier or brand-department confirmation:

- Booth/environment: booth backdrop, roll-up banner, horizontal banner, hoarding, wayfinding.
- Industrial site: workwear, helmets, factory signage, equipment nameplates.
- Packaging/logistics: export packaging, transport marks.
- Vehicles: side, rear, and detail logo placement.

For physical outputs, confirm material, viewing distance, print process, supplier constraints, and physical color proof before final delivery.
