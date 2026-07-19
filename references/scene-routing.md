# Scene Routing

Use this file to choose workflow, references, and output structure.

## Intent Types

| User Intent | Action |
|---|---|
| "按公司版式标准优化" / "按照品牌规范改一下" | Audit current material, identify violations, then propose or implement revised layout. |
| "检查是否符合 VI / 品牌规范" | Run compliance review using `validation-rules.md`; output pass/warning/fail. |
| "生成品牌应用场景示例图" | Build a structured scene spec first; use approved assets and hard gates before image generation. |
| "做一个报价单 / PI / Price List" | Use sales document pattern in `application-patterns.md`; keep table, totals, terms, bank, seal, and page modules fixed. |
| "做官网 / Banner / 公众号封面" | Use website/social dimensions and image overlay rules. |
| "做 AI 工具 / 数据看板 / Web UI" | Use UI density, navigation, table, state-color, and contrast rules. |
| "做 PPT / PDF / HTML 汇报" | Use office document hierarchy, cover, section, data, table, conclusion, and end-page patterns. |
| "做 Word / DOCX 汇报、报价单、PI、Price List" | Read `docx-rules.md`, prepare `nhd-report.dotx` as the working DOCX base, apply named NHD styles, then run DOCX validation. |

## Scene Inputs To Ask Or Infer

Infer when safe; ask only when the missing value would change the output materially.

| Input | Default |
|---|---|
| Audience | Internal if not public-facing; external for sales, website, social, quote, PI, brochure. |
| Language | Follow user content; if mixed, Chinese primary unless the artifact is for overseas sales. |
| Canvas | Use platform or scene defaults from `application-patterns.md`. |
| Brand strictness | External/public-facing = strict; internal tools = strict tokens but higher density allowed. |
| Output mode | If visual generation is requested, create a scene spec before final visual prompt or code. |

## Output Modes

| Mode | Use When | Required Output |
|---|---|---|
| Audit | Existing layout/image/doc is provided | Findings ordered by severity, then corrected plan. |
| Optimization | User wants improvement | Revised layout plan and concrete edits. |
| Generation | User wants new material | Scene spec, prompt/code/document, validation summary. |
| Template | Repeatable business asset | Stable modules, editable fields, validation checklist. |
| Validator | Need enforcement | JSON or checklist result with pass/warning/fail. |

## Deterministic-First Rule

For text-heavy documents, sales files, dashboards, and UI screens, prefer deterministic layout with HTML/CSS, document tooling, or structured templates. Use bitmap image generation mainly for:

- background photography or illustration;
- early visual exploration;
- non-final concept examples.

Do not rely on image generation to render precise tables, invoices, fine text, logo geometry, or compliance-critical typography.
