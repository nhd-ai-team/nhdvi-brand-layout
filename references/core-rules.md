# Core Rules

Read this for every task using `nhdvi-brand-layout`.

## Source

- Source site: `https://chinanhdvi.netlify.app/`
- Source version: `v2.0 · 2026`
- Local structured source: `nhdvi-品牌视觉识别与版式规范.md`
- This skill bundles the extracted assets under `assets/`.

## Brand Foundation

- Chinese first mention: `江苏新宏大集团`; later: `新宏大`.
- English first mention: `Jiangsu New Hongda Group (NHD)`; later: `NHD`.
- Brand English name: always use `NEW HONGDA`.
- Slogan CN: `进步源自创新，微小可以宏大。`
- Slogan EN: `Progress Originates from Innovation. Many a Micro Makes a Macro.`
- Tone: clear, precise, credible, engineering-minded, concrete, not exaggerated.
- Avoid unsupported superlatives such as 全球第一, 行业最强, 世界顶尖, 零故障, 完美解决方案.

## Hard Gates

| Area | Must Do |
|---|---|
| Logo | Keep aspect ratio; preserve D-arc clear space; avoid complex background interference; never redraw with text. |
| Minimum logo size | Digital minimum 20 px high; print minimum 0.5 cm high. Recommended header/name-card 40 px / 1 cm; cover/report 80 px / 2 cm; large display 160 px / 4 cm. |
| Font | Use MiSans VF. Do not use synthetic italic, decorative fonts, or text-made logos. |
| Grid | Main grids use powers of 2: 2 / 4 / 8 / 16 / 32 / 64. Avoid 3 / 5 / 6 / 7 as primary grid columns. |
| Margins | Divide columns inside the live area after margins are set. Do not divide from canvas edge when margins exist. |
| Gutters | Decide live area and gutter first, then calculate equal column widths. Do not insert gutters into already divided columns. |
| Color | Use brand red for identity, emphasis, current navigation, primary actions, and key data. Do not use brand red for error/destructive states. |
| Contrast | Body/small/table text at least 4.5:1; icons, boundaries, large type, and graphics at least 3:1. |
| Imagery | Put text/logo on clean low-complexity areas; darken, blur, or mask busy images before overlaying text. |

## Color Tokens

| Token | Hex | Role |
|---|---|---|
| Brand Red / 炽红 | `#E1262B` | Logo, primary action, current navigation, brand title, short emphasis, key data. |
| White | `#FFFFFF` | Background, reverse text/logo. |
| Gray100 | `#0F0F0F` | Main text, dark display background. |
| Gray90 | `#1C1C1C` | Dark background/layer. |
| Gray80 | `#2E2E2E` | Dark cards/structure. |
| Gray60 | `#5C5C5C` | Secondary text. |
| Gray50 | `#757575` | Supporting text. |
| Gray40 | `#999999` | Metadata/disabled. |
| Gray30 | `#BDBDBD` | Low-priority borders. |
| Gray20 | `#E0E0E0` | Dividers/borders. |
| Gray10 | `#F5F5F5` | Cards/light surfaces/table background. |
| Success | `#1A8754` | Complete, passed, normal, submitted. |
| Warning | `#D97706` | Risk, pending confirmation, non-blocking warning. |
| Error | `#B91C2C` | Error, failure, dangerous, destructive, blocking state. |
| Info | `#1E5F8C` | Help, explanation, system notice. |

Default ratio: neutral colors about 70%, brand red about 20%, functional colors about 10%. Formal documents should use more neutral color and less red.

## Typography

| Level | Use | Size | Weight | Line Height | Tracking |
|---|---|---:|---:|---:|---:|
| Display | Hero, booth, video intro | 56 px / 42 pt | 700 | 1.1 | -0.02em |
| H1 | Page/chapter title | 40 px / 30 pt | 700 | 1.15 | -0.01em |
| H2 | Section/card group | 32 px / 24 pt | 700 | 1.25 | -0.01em |
| H3 | Module/spec item | 24 px / 18 pt | 700 | 1.3 | 0 |
| H4 | Card/table group | 20 px / 15 pt | 600 | 1.4 | 0 |
| Body Large | Manual/report body | 17 px / 13 pt | 400 | 1.75 | 0 |
| Body | Web/PPT/email body | 15 px / 11 pt | 400 | 1.7 | 0 |
| Small | Notes/table/footnote | 13 px / 10 pt | 400 | 1.6 | +0.01em |
| Caption | Caption/copyright/min print | 12 px / 9 pt | 400 | 1.5 | +0.02em |
| Label | UI label/nav | 11 px / 8 pt | 600 | 1.4 | +0.08em |

Responsive type:

| Level | Desktop >=1280 | Tablet 768-1279 | Mobile <768 |
|---|---:|---:|---:|
| Display | 56 px | 44 px | 36 px |
| H1 | 40 px | 34 px | 28 px |
| H2 | 32 px | 28 px | 24 px |
| H3 | 24 px | 22 px | 20 px |
| H4 | 20 px | 18 px | 17 px |
| Body Large | 17 px | 17 px | 16 px |
| Body | 15 px | 15 px | 15 px |

## Mixed Chinese, English, and Numbers

- Add a half-width space between Chinese and Latin letters or Arabic numbers.
- Use Arabic numerals, not Chinese numerals, for quantities.
- Add a half-width space between values and units, except `%`.
- Use Chinese full-width punctuation in Chinese body text; use half-width punctuation in English or data tables.
- Prefer one main language in titles. If bilingual, make Chinese primary and English smaller/lower contrast.

## Image Style

Keywords: clean, bright, calm, restrained, low-saturation, metallic, precise, technological, reliable.

Prefer ordered factory depth, equipment arrays, production lines, geometric structure, clear lighting, low clutter, precision details, and limited brand-red accents.

Do not use WebP, SVG, HEIC/HEIF, or TIFF as final photography formats. SVG is acceptable for vector graphics only.
