---
name: nhdvi-brand-layout
description: New Hongda / NHD brand visual identity, layout, UI/UX, document, social media, video, website, sales-document, dashboard, PPT, Word, PDF, and brand-application guidance. Use when the user asks to follow company layout standards, optimize a layout by New Hongda brand rules, check whether a design follows NHD VI/brand/layout rules, generate brand application scenario examples, create or revise NHD-branded UI, sales documents, marketing banners, video end cards, social covers, official documents, dashboards, or any output mentioning NHD, NEW HONGDA, 新宏大, 江苏新宏大集团, 公司版式标准, 品牌规范, VI规范, 版式优化, 品牌应用, MiSans, 炽红, 2x grid, or 品牌应用场景示例图.
---

# NHD Brand Layout

Use this skill to apply New Hongda's brand visual identity and layout rules to design, content, and UI/UX work. Treat the bundled references as the source of truth for brand decisions.

## Operating Rules

- Start by classifying the user's task into one or more scenes: brand audit, layout optimization, new layout generation, brand application example, sales document, web/UI, social/video, office/PPT/Word/PDF, or offline material.
- Load only the reference files needed for that scene.
- Prefer deterministic composition for text-heavy or compliance-heavy outputs: create a structured layout/spec first, then render or edit with a tool only after the spec passes checks.
- Never invent finalized rules for Chapter 07 decorative graphic language. Mark D-arc graphics, patterns, and decorative extensions as exploratory unless the user provides approved source rules.
- For brand-sensitive outputs, return a short compliance note that states which rules were applied and which items still need human or brand-department confirmation.

## Reference Routing

- For any task: read `references/core-rules.md`.
- For any visual styling, layout, UI, document, or review task: read `references/design-tokens.md`.
- For Word or DOCX generation, editing, template work, or review: read `references/docx-rules.md` and use `assets/templates/nhd-report.dotx` as the required base.
- For choosing workflow and output type: read `references/scene-routing.md`.
- For social/video, official account, website, sales files, AI tools, dashboards, office documents, presentations, or offline applications: read `references/application-patterns.md`.
- For validation, review, acceptance tests, or "is this compliant": read `references/validation-rules.md`.
- For generating a structured prompt, image/layout brief, or renderer input: read `references/scene-spec-format.md`.
- For unresolved source issues and explicit non-rules: read `references/known-gaps.md`.

## Workflow

1. Identify scene, output format, audience, canvas size, language, and whether the user is asking for audit, optimization, or generation.
2. Load the routed references and extract the relevant hard rules.
3. Create a layout plan before visual generation: canvas, grid, safe area, logo placement, typography levels, color roles, image treatment, and content hierarchy.
4. Apply hard gates first: logo integrity, MiSans VF, 2x grid, color semantics, contrast, text overflow, and safe areas.
5. Apply scene-specific patterns: sales document modules, social/video safe zones, website banner dimensions, dashboard density, or office-document hierarchy.
6. Produce the requested artifact, prompt, code, document, or critique.
7. Finish with a compliance summary: pass, warning, and unresolved items.

## Output Protocol

When generating or revising a layout, include these fields unless the user asked for a different format:

- `scene`: the recognized application scene.
- `canvas`: size, ratio, and platform constraints.
- `rules_applied`: the NHD rules used.
- `layout_plan`: grid, safe area, logo, typography, color, imagery, and modules.
- `content`: final copy or structured content.
- `validation`: pass/warning/fail checks.
- `pending_confirmation`: items needing brand department, print supplier, or source-material confirmation.

For machine-checkable specs, use `references/scene-spec-format.md` and optionally run:

```bash
python scripts/validate_scene_spec.py path/to/scene-spec.json
```

For DOCX output, run the required hard gate after rendering:

```bash
python scripts/validate_docx.py path/to/report.docx
```

## Asset Use

- Use `assets/assets/fonts/MiSans_VF.ttf` as the default font asset.
- For DOCX work, start from `assets/templates/nhd-report.dotx` via `scripts/prepare_docx_from_template.py`; do not create an NHD Word document from Word defaults or a blank `Document()`.
- Use `assets/assets/logo/logo_x.svg` for the standard digital logo when source artwork is needed.
- Use files under `assets/assets/layout/` as visual references for grid, margin, gutter, and mini-unit rules.
- Use `assets/SVG/` for video end-card references.
- Use `assets/assets/homepage/` and `assets/assets/images/` as photography style references.
- Use `assets/assets/seal/official-seal.png` only for sales-document or seal-zone examples; do not place a seal casually in marketing visuals.

## Quality Bar

A result is not acceptable if it stretches the logo, uses non-NHD primary colors, treats brand red as error red, uses a non-2x main grid, overlays small text directly on complex images, uses decorative graphics from Chapter 07 as finalized rules, omits a compliance note for brand-sensitive work, or creates a Word output without the NHD DOCX template and DOCX validation.
