# {{PRODUCT_NAME}} — Design

Source of truth for how the product looks and behaves. Update this file *before* changing the UI.

## Direction
<!-- 2–3 sentences. Must feel: … Must NOT feel: … -->

## Tokens

### Color (shadcn/ui CSS variables)
| Token | Light | Dark (optional) | Use |
|---|---|---|---|
| --background | | | page |
| --foreground | | | body text |
| --card | | | surfaces |
| --muted-foreground | | | secondary text |
| --primary | | | main actions |
| --primary-foreground | | | text on primary |
| --border | | | dividers, inputs |
| --destructive | | | errors, delete |
Contrast checked: text/background ≥ 4.5:1.

### Typography
- Families:
- Scale: xs 12 · sm 14 · base 16 · lg 18 · xl 20 · 2xl 24 · 3xl 30 · 4xl 36
- Weights:

### Spacing, radius, shadow
- Spacing: 4 · 8 · 12 · 16 · 24 · 32 · 48
- Radius:
- Shadow:

### Motion
- Durations: 150 ms (hover/press), 200–250 ms (enter/exit). Honor `prefers-reduced-motion`.

### Components
<!-- shadcn/ui components used + custom variants -->

### Do / Don't
- Do: one primary button per screen.
- Don't:

## Screens

### SCR-01 {{Name}}
- **Purpose:**
- **Route:** `/`
- **Reached from / leads to:**
- **Satisfies:** FR-01
- **Elements (in order):**
- **States:** empty · loading · error · success
- **Microcopy:**
