# AIwithVishal — Brand Assets (project mirror)

> Project-local mirror of brand rules. Source of truth lives at
> `~/personal/aiwithvishal-brand/`. This folder is a snapshot for any agent
> working inside `gmaps-lead-scraper/` so it doesn't need to leave the repo
> to make brand-aligned content (README updates, demo screenshots, post drafts).

---

## Brand: AIwithVishal

- **Owner:** Vishal Prasad
- **Tagline:** AI Automation Consulting for Indian founders.
- **Pillars:** code-first, beginner-friendly, daily-life analogies, numbers over buzzwords.

## Dark mode is default

Every UI surface (web, dashboard, doc preview, lead-export Excel theme) defaults to dark.
Light mode is optional, never required.

## Palette (working — see `../../config/brand.yaml`)

| Role | Hex | Use |
|---|---|---|
| Background dark | `#0A0E14` | App canvas |
| Surface elevated | `#13181F` | Cards, panels |
| Text primary | `#E4E8EE` | Body text |
| Text secondary | `#8B95A5` | Captions, metadata |
| Accent primary | `#7C5CFC` | CTAs, active states, chart highlights |
| Accent secondary | `#FF9A4D` | Warnings, status pills |
| Line / divider | `#1F262F` | Subtle separators |

> Final palette is locked in `../../config/brand.yaml` — that file is the source
> of truth this project reads from.

## Voice (banned words — quick reference)

These are red flags for AI-slop or influencer-speak. Do not let agent-generated
README / commit / output strings include them:

`excited`, `thrilled`, `delighted to share`, `leverage`, `transformative`,
`game-changing`, `synergy`, `best-in-class`, `world-class`, `unlock`,
`revolutionary`, `empower`, `cutting-edge`, `dive deep`.

When tempted to use one, default to plain past-tense verbs: `shipped`,
`built`, `tested`, `cut latency from X to Y`.

## How this is used inside this repo

- README copy stays in Vishal voice (no buzzwords).
- Any Excel theme or HTML preview uses the palette above.
- Commit messages use lowercase, plain verb-first phrasing.
- Generated screenshots for the portfolio match dark-mode default.

Full source: `~/personal/aiwithvishal-brand/` — `palette/`, `voice/`, `formats/`, `design/`.
