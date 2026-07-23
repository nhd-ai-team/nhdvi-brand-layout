# Design Tokens

Use this file whenever a task needs visual decisions that are independent of its supplied content: color, type, spacing, radius, borders, icons, or density. These values apply only to scenes already supported by this skill; do not infer a new application scene from them.

## Use Rules

- Use tokens instead of ad-hoc values wherever the output format supports them.
- Preserve supplied copy, images, data, and fields. Adjust their presentation, not their meaning.
- Use a 2x spacing rhythm. Choose the smallest token that preserves hierarchy and readability.
- Treat values marked as defaults as adjustable only when a routed scene reference gives a stricter requirement.

## Color

| Token | Value | Use |
|---|---|---|
| `brand-red` | `#E1262B` | Identity, primary action, current navigation, short emphasis, key data. Never error or destructive state. |
| `white` | `#FFFFFF` | Light background; reverse text and logo. |
| `gray-100` | `#0F0F0F` | Primary text; dark display background. |
| `gray-90` | `#1C1C1C` | Dark background or layer. |
| `gray-80` | `#2E2E2E` | Dark surface or structure. |
| `gray-60` | `#5C5C5C` | Secondary text. |
| `gray-50` | `#757575` | Supporting text. |
| `gray-40` | `#999999` | Metadata or disabled text. |
| `gray-30` | `#BDBDBD` | Low-priority border. |
| `gray-20` | `#E0E0E0` | Divider or border. |
| `gray-10` | `#F5F5F5` | Light surface, table background, or grouped field. |
| `success` | `#1A8754` | Complete, passed, normal, submitted. |
| `warning` | `#D97706` | Risk, pending confirmation, non-blocking warning. |
| `error` | `#B91C2C` | Error, failure, dangerous, destructive, blocking state. |
| `info` | `#1E5F8C` | Help, explanation, system notice. |

Default distribution: neutrals about 70%, brand red about 20%, functional colors about 10%. In formal documents, reduce brand red further and rely on neutral structure.

## Typography

Use MiSans VF. Do not use synthetic italics, decorative typefaces, or text-made logos.

| Role | Digital / Print | Weight | Line height | Tracking |
|---|---:|---:|---:|---:|
| Display | 56 px / 42 pt | 700 | 1.10 | -0.02em |
| H1 | 40 px / 30 pt | 700 | 1.15 | -0.01em |
| H2 | 32 px / 24 pt | 700 | 1.25 | -0.01em |
| H3 | 24 px / 18 pt | 700 | 1.30 | 0 |
| H4 | 20 px / 15 pt | 600 | 1.40 | 0 |
| Body large | 17 px / 13 pt | 400 | 1.75 | 0 |
| Body | 15 px / 11 pt | 400 | 1.70 | 0 |
| Small | 13 px / 10 pt | 400 | 1.60 | +0.01em |
| Caption | 12 px / 9 pt | 400 | 1.50 | +0.02em |
| Label | 11 px / 8 pt | 600 | 1.40 | +0.08em |

For responsive digital outputs, use Display/H1/H2/H3 values of `56/40/32/24 px` on desktop, `44/34/28/22 px` on tablet, and `36/28/24/20 px` on mobile. Keep body text at `15 px` minimum; use `16 px` for body large on mobile.

## Spacing And Layout

| Token | Value | Typical use |
|---|---:|---|
| `space-1` | 4 px | Tight icon or inline adjustment. |
| `space-2` | 8 px | Label-to-value or compact control gap. |
| `space-3` | 12 px | Related text or compact module gap. |
| `space-4` | 16 px | Standard control, card, or paragraph gap. |
| `space-6` | 24 px | Module gap or standard gutter. |
| `space-8` | 32 px | Section padding or medium gutter. |
| `space-12` | 48 px | Major section gap. |
| `space-16` | 64 px | Page margin or large section gap. |

- Use only multiples of 2 for main spacing, grids, margins, and gutters.
- Use 2/4/8/16/32/64 columns or clearly nested 2x blocks for primary grids.
- Set the live area and gutter before calculating equal column widths. Divide columns inside the live area, never from the canvas edge when margins exist.
- Do not use corner radius above `8 px` unless an existing supplied artifact requires it. Prefer `0/2/4/8 px`.
- Default borders use `1 px` `gray-20`; use `gray-30` only for low-priority separation. Avoid decorative shadows; use a subtle neutral shadow only when elevation is necessary for interaction.

## Icons And Content Fit

- Use one icon library per output. For UI, prefer Material Symbols Rounded where available; use `20/24/40/48 px` icon sizes.
- Keep body, small, and table text at contrast ratio `4.5:1` or greater; large type, icons, boundaries, and graphics require `3:1` or greater.
- Do not shrink type below its role minimum to force content into a fixed module. Reflow, increase module height, paginate, or truncate only when the scene allows it.
- In Chinese copy, add a half-width space between Chinese and Latin letters or Arabic numbers, and between values and units except `%`.
