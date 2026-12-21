# UI guidelines

Derived from `docs/reference/Tracky_Design.md` (about 80% of it), adapted from a marketing page
to a data-dense app. Where this file and the reference disagree, this file wins.

Mood: a warm paper notebook. Calm, minimal, elegant, with small playful touches that hint at what
the user can do.

## Hard rules

- No emojis. No glowing or pulsing status dots: status is always a text badge.
- Icons: `lucide-react` only, 16px in dense UI and 20px in nav, stroke width 1.75.
- Light theme only.
- Components use semantic tokens (below), never raw hex values.
- Every animation respects `prefers-reduced-motion`.

## Color

### Palette (from the reference, plus two additions)

| Name | Value | Use |
|---|---|---|
| Inkwell Navy | `#151b31` | Primary text, primary buttons, strong borders |
| Graphite | `#333333` | Secondary text, icon strokes |
| Slate | `#6d6f75` | Muted text, captions, placeholder |
| Ash Canvas | `#f2f2f2` | Page background |
| Paper White | `#ffffff` | Cards, panels, inputs |
| Warm Stone | `#e8e7e5` | Hairline borders, dividers, shadow tint |
| Coral Emphasis | `#ff5858` | Accent fills and large text only; at most one per visual zone |
| Coral Ink (new) | `#c93a3a` | Small coral text (meets 4.5:1 on white): Urgent, overdue, errors |
| Mint Pulse | `#86e0c1` | Done / success fills |
| Butter Yellow | `#fedf89` | Waiting / attention fills, announcement banners |
| Soft Blue (new) | `#c9dcff` | In-progress fills |

No other accent colors.

### Semantic tokens

```css
:root {
  --bg: #f2f2f2;
  --surface: #ffffff;
  --surface-inverse: #151b31;
  --text: #151b31;
  --text-secondary: #333333;
  --text-muted: #6d6f75;
  --text-inverse: #ffffff;
  --border: #e8e7e5;
  --border-strong: #6d6f75;
  --primary: #151b31;
  --primary-text: #ffffff;
  --accent: #ff5858;
  --accent-text: #c93a3a;
  --focus-ring: 0 0 0 3px rgba(21, 27, 49, 0.25);

  --status-neutral-bg: #f2f2f2;
  --status-progress-bg: #c9dcff;
  --status-waiting-bg: #fedf89;
  --status-blocked-bg: #ffe0e0;
  --status-done-bg: #86e0c1;
}
```

## Status and priority

Badge: tinted background, Inkwell Navy text, Inter 12px / 500, 8px radius, 4px 10px padding,
no border, no dot.

| Status | Background |
|---|---|
| Planned, To do | neutral (ash), with a 1px warm-stone border so it shows on ash backgrounds |
| In progress | progress (soft blue) |
| On hold, In review | waiting (butter) |
| Blocked | blocked (coral tint), text in coral ink |
| Done, Completed | done (mint) |
| Cancelled | neutral, text in slate with line-through |

Priority: Lucide `signal-low` / `signal-medium` / `signal-high` icon plus a label in graphite.
Urgent uses `alert-triangle` with label and icon in coral ink.

## Typography

- **UI and body**: Inter 400/500/600, letter-spacing -0.01em.
- **Display**: Bagel Fat One (Google Fonts, a free substitute for GRIFTER), letter-spacing 0.03em.
  Only for page titles (36px), auth screen headlines (48px) and empty-state headlines (24px).
  Never for buttons, nav, labels, tables or body text.

| Token | Size / line height | Use |
|---|---|---|
| caption | 12 / 1.5 | badges, meta, timestamps |
| body-sm | 14 / 1.55 | tables, cards, forms (the default in app screens) |
| body | 16 / 1.55 | descriptions, notes |
| subheading | 20 / 1.4 | section headers (Inter 600) |
| heading-sm | 24 / 1.3 | drawer titles (Inter 600), empty states (display) |
| heading | 36 / 1.2 | page titles (display) |
| heading-lg | 48 / 1.16 | auth screens (display) |

## Spacing, shape, elevation

- 4px base: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64.
- Radius: 8px for buttons, inputs, badges and Kanban cards; 16px for panels and project cards;
  24px for large feature surfaces. Never below 8px on interactive elements.
- Shadows are warm, not black:
  - rest: `0 1px 4px rgba(138, 133, 125, 0.2)`
  - hover / raised: `0 4px 12px rgba(138, 133, 125, 0.25)`
  - dragging: `0 12px 24px rgba(138, 133, 125, 0.35)`

## Layout

- App shell: a left sidebar (240px, collapsible to 64px icons) with nav and the project switcher;
  a top bar with page title, view switcher (Board / List / Calendar) and user menu; the content
  area on Ash Canvas.
- Content max width is 1200px for forms and detail pages; board and calendar use the full width.
- The task detail opens as a 480px right-side drawer, so the board stays visible behind it.

## Components

- **Primary button**: navy background, white text, Inter 14px / 500, 8px radius, 10px 16px padding.
- **Ghost button**: transparent, 1px warm-stone border, navy text; on hover the background turns ash.
- **Input**: white, 1px warm-stone border, 8px radius; on focus the border is navy plus the focus ring.
- **Kanban card**: white, 8px radius, 12px padding, rest shadow. Shows title, priority icon,
  assignee avatar and due date (coral ink when overdue).
- **Inverse panel**: navy surface with white text, used sparingly (for example the auth screen side
  panel or a project summary header).
- **Avatar**: circle with initials on ash, navy text; co-owners get a 2px navy ring.

## Motion: hint, don't perform

| Interaction | Behavior |
|---|---|
| Hover on a card or row | 150ms ease-out: shadow from rest to hover, translateY(-1px) |
| Hover on a button | 150ms background shift |
| Drawer / modal | 220ms ease-out slide or fade; 160ms to close |
| Dragging a Kanban card | tilt about 2deg, scale 1.02, dragging shadow |
| Drop target column | dashed 1.5px navy outline and a faint ash tint |
| Active nav item | hand-drawn coral squiggle underline (SVG) |
| New item added | 200ms fade + slide in from 4px |
| Empty column on hover | a ghost "+ Add task" card appears |

Under `prefers-reduced-motion: reduce`, drop all transforms and keep only opacity and color changes.

## Illustration

- No Tracky assets (bunny mascot, logo, name).
- Small original line doodles (navy stroke, optional mint/blue fill) appear only in empty states
  and on auth pages. Never in dense views.

## Do / Don't

- Do keep the canvas warm (ash plus white), with navy doing most of the work.
- Do use coral for exactly one thing per zone (an overdue date, an Urgent label, a destructive action).
- Don't use pure black for fills, or cold `rgba(0,0,0,...)` shadows on cards.
- Don't stack heavy shadows; elevation stays subtle.
- Don't introduce new colors beyond the palette above.
