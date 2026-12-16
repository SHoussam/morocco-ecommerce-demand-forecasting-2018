# Design System — Observatoire Économique (E-Commerce Maroc 2018)

Durable visual design specification extracted from the built French academic presentation surfaces (`web/index.html`, `web/exploration.html`, mirrored in `docs/`).

## Visual World & Mode

- **Mode:** Operate (academic jury defense & interactive Q&A inspection for *Analyse des données*).
- **World:** *Observatoire Économique* — authoritative Moroccan central-bank monograph clarity paired with live interactive Plotly/SVG analytics, engineered for classroom projector legibility and laptop drill-down.

## Color Tokens

| Token | Hex | Role |
|---|---|---|
| `--shell` | `#0E2A2F` | Deep slate-cedar observatory header, active segmented buttons, dark hover tooltips, drawer/modal headers |
| `--shell-elevated` | `#15383E` | Elevated controls and badges inside the dark shell |
| `--shell-border` | `#214950` | Hairline separators inside dark chrome |
| `--shell-ink` | `#F5F2EB` | Primary light foreground on dark shell |
| `--shell-muted` | `#B6CDD1` | Secondary muted text on dark shell |
| `--ground` | `#EEF2F3` | Cool mineral alabaster-slate page canvas |
| `--surface` | `#FFFFFF` | Analytical plate background |
| `--surface-warm` | `#F6F8F9` | Plate header strips, filter selects, validation rail |
| `--border` | `#D4DFE1` | Standard 1px plate and table hairlines |
| `--border-strong` | `#B4C4C8` | Interactive input borders and footer rules |
| `--ink` | `#102024` | Primary body and heading ink |
| `--ink-muted` | `#3A5056` | Secondary descriptions and chart subtitles |
| `--ink-soft` | `#4D6166` | Tertiary uppercase labels (≥6:1 contrast on light surfaces) |
| `--prussian` | `#0E5A64` | Primary data series (SARIMA, quantities, primary bars, primary CTA) |
| `--saffron` | `#C47A18` | Secondary series (Holt-Winters, Ramadan window, active cross-filter highlight, shell bottom rule) |
| `--saffron-bright` | `#F2B449` | High-contrast saffron text on dark `--shell` backgrounds (≥6.4:1) |
| `--terracotta` | `#B83B28` | Negative profit, deficits, Pareto 80% curve, ACF/PACF significance outliers |
| `--emerald` | `#1E7358` | Positive margins, model outperformance, CA series, weekly seasonality |
| `--plum` | `#5B4B8A` | Payment methods and STL residuals |

## Typography

- **Display / UI Controls:** `Archivo` (500, 600, 700), tight display tracking (`-0.02em` to `-0.03em`), `text-wrap: balance`.
- **Body Prose:** `Source Sans 3` (400, 500, 600, 700), 16px base, `line-height: 1.54–1.58`, measure ≤74ch.
- **Tabular Data & Plate Codes:** `Azeret Mono` (400, 500, 600) with `font-variant-numeric: tabular-nums` for MAD currency, MAE/RMSE/WAPE metrics, p-values, dates, and plate codes (`PL. 00` – `PL. 07`).
- **Minimum UI Floor:** All functional labels and table headers stay ≥12px (`0.75rem`).

## Signature Patterns

1. **Committed Observatory Shell:** Sticky `#0E2A2F` top navigation bar anchored by a 2px saffron (`#C47A18`) bottom rule and direct action button to the live 500-transaction explorer/inspector.
2. **Numbered Analytical Plates (`PL. 00` – `PL. 07`):** Every chart sits inside a crisp white bordered plate with a `#F6F8F9` header strip carrying its dark mono code badge, title, and segmented metric/granularity controls.
3. **Forecast Horizon Split-Curtain (`PL. 00`):** Separates historical 2018 observations from the 28-day projected horizon with a vertical saffron rule, shaded projection zone, upper/lower 95% CI hairlines, and an interactive hover crosshair tooltip.
4. **High-Contrast Dark Hover Tooltips:** Both the custom SVG simulator and all 8 Plotly.js charts use `#0E2A2F` tooltips with `#F5F2EB` text and `#C47A18` borders for instant projector legibility.
5. **Cross-Filtering & Slide-Over Inspector:** Clicking any bar, bubble, city, or date highlights the active selection in saffron, updates the 6-column tabular KPI ledger, and opens the slide-over transaction inspector with live search and CSV export.
