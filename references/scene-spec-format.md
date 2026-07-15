# Scene Spec Format

Use this when generating a visual prompt, layout, HTML/CSS, document template, or renderer input.

## Required JSON Shape

```json
{
  "scene": "social-video | website-banner | sales-document | dashboard-ui | office-document | ppt | offline-material | brand-audit",
  "output_intent": "audit | optimize | generate | template | validate",
  "audience": "internal | external",
  "language": "zh | en | bilingual",
  "canvas": {
    "width": 1920,
    "height": 1080,
    "unit": "px",
    "ratio": "16:9"
  },
  "brand": {
    "logo_variant": "brand-red | white | black-special-approval",
    "logo_position": "top-right",
    "logo_min_height": "80px",
    "logo_clearspace": "D-arc",
    "font": "MiSans VF"
  },
  "grid": {
    "columns": 8,
    "margin": "64px",
    "gutter": "24px",
    "mini_unit": "8px"
  },
  "color": {
    "background": "#FFFFFF",
    "text_primary": "#0F0F0F",
    "brand": "#E1262B",
    "error": "#B91C2C",
    "warning": "#D97706",
    "success": "#1A8754",
    "info": "#1E5F8C"
  },
  "typography": [
    {
      "role": "title",
      "level": "H1",
      "size": "40px",
      "weight": 700,
      "line_height": 1.15
    }
  ],
  "modules": [
    {
      "id": "hero-title",
      "type": "text",
      "content": "..."
    }
  ],
  "imagery": {
    "source": "factory photo | product photo | none",
    "treatment": "clean area | darken 40% | blur | mask",
    "overlay_allowed": true
  },
  "validation": {
    "logo": "pending",
    "font": "pending",
    "grid": "pending",
    "color": "pending",
    "contrast": "pending",
    "text_fit": "pending"
  },
  "pending_confirmation": []
}
```

## Prompt Building Rules

When converting a scene spec into an image-generation prompt:

- Mention NEW HONGDA / NHD only as brand identity, not as free-form logo drawing instructions if an official logo asset will be composited later.
- Keep text short; do not ask image generation to render fine tables or detailed invoice text.
- State brand red `#E1262B`, white, and neutral gray roles explicitly.
- State MiSans VF typography and 2x grid as composition requirements.
- State logo as "reserved official logo area" when the actual asset will be composited later.
- For photo backgrounds, describe clean bright industrial factory, low saturation, metallic precision, ordered perspective, and limited red accents.

## Renderer Preference

For exact outputs, render with HTML/CSS, document tooling, or a template engine. Use image generation for photography/background/early concept, then compose official logo and text deterministically.
