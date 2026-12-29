# Validation Rules

Use this for review, acceptance, and regression testing.

## Severity

| Severity | Meaning |
|---|---|
| Fail | Violates a hard gate; do not ship. |
| Warning | Possibly acceptable but needs brand, supplier, or scenario confirmation. |
| Pass | Meets the known rule. |

## Hard-Gate Checklist

| Check | Pass Condition |
|---|---|
| Logo ratio | Logo is not stretched, compressed, rotated, shadowed, recolored, or redrawn. |
| Logo safety | D-arc clear space is preserved; no text, edge, image crop, or other mark intrudes. |
| Logo size | Digital >= 20 px high; print >= 0.5 cm high; scene recommendations followed where possible. |
| Logo background | Brand-red logo only on white/light neutral; white logo on red, dark, photo, or complex background. |
| Font | MiSans VF or approved temporary fallback; no synthetic italic or decorative font. |
| Grid | Primary layout uses 2 / 4 / 8 / 16 / 32 / 64 columns or a clearly nested 2x block. |
| Margins | Columns are divided inside live area, not from canvas edge when margins exist. |
| Gutters | Gutters are consistent; all columns remain equal width. |
| Brand red | Brand red is identity/action/emphasis only; not error/destructive state. |
| Functional color | Error/warning/success/info states use proper tokens and include text/icon/structure. |
| Contrast | Body/small/table text >= 4.5:1; graphics/icons/large text >= 3:1. |
| Image overlay | Text/logo sits on clean area or processed background; no small text on busy photo. |
| Text fit | Titles, buttons, tables, captions, and labels do not overflow or collide. |
| Chapter 07 | Decorative graphics are not treated as finalized official rules. |

## Scene Checks

| Scene | Extra Checks |
|---|---|
| Social/video | Horizontal and vertical versions respect safe areas; subtitles do not collide with logo/platform controls. |
| Video end card | Canvas is `1920 x 1080` or `1080 x 1920`; logo/slogan alignment follows video end-card rule. |
| Website/news | Required dimensions are respected; image focus and title remain visible after crop. |
| SEO banner | `1567 x 259`; title is short; content is not over-dense. |
| Sales document | A4/8-column; header, table, totals, terms, bank, seal zone, footer are stable and non-overlapping. |
| Dashboard/UI | Status colors are semantic; navigation/current state uses brand red; table density stays readable. |
| PPT/report | Cover, section, data, table, conclusion, and ending page hierarchy is consistent. |
| Physical material | Viewing distance, print process, physical color, and supplier constraints are flagged. |

## Acceptance Tests

`scripts/validate_scene_spec.py` checks declared JSON fields only. Its `SPEC_PASS` result does not certify the rendered document or image. `PASS_WITH_WARNINGS` still requires the listed review. Inspect the final artifact separately for logo integrity, text fit, contrast, image treatment, and source authorization.

Use these sample prompts to forward-test the skill:

- `我需要按照我们公司的版式标准进行版式优化。`
- `帮我检查这张公众号封面是否符合新宏大 VI。`
- `生成一张 NEW HONGDA 工厂视频 16:9 封底示例图。`
- `做一个 Proforma Invoice 模板，要符合公司品牌规范。`
- `把这个 AI 数据看板改成新宏大的 UI 风格。`
- `做一张 SEO Banner，尺寸 1567 x 259。`
- `给这个 PPT 封面做品牌化版式建议。`
- `这个设计里品牌红能不能作为错误提示颜色？`

Negative trigger tests:

- Generic personal poster with no NHD/company brand requirement.
- Pure translation request.
- Code-only bug unrelated to UI, documents, or brand.
- Data analysis with no output layout/design/document requirement.
- Generic image generation not mentioning NHD, company layout, VI, or brand standards.

## Compliance Summary Format

Return:

```text
合规结论：Pass / Warning / Fail
已应用规则：...
主要问题：...
需要确认：...
下一步：...
```
