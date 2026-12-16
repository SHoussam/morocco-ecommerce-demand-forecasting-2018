# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Primary audience:** Academic jury (professors of *Analyse des données*) and classmates evaluating the project during live oral presentation and defense.
- **Usage context:** Projected on a classroom/amphitheater screen during a live defense, and explored interactively on a laptop by jury members inspecting methodology, data quality, and statistical rigor.

## Product Purpose

Present and demonstrate a statistical demand forecasting study on 2018 Moroccan e-commerce transactions (*Moroccan E-Commerce Sales and Orders (2018)*, Kaggle) across two unified French-language web surfaces:
1. **Démonstration & Simulateur de prévision (`web/index.html`)** — Explains the analytical pipeline, methodological discipline, stack, scope, and provides an interactive 28-day forecasting workbench (SARIMA(p,d,q)(P,D,Q)₇, Holt-Winters, Seasonal Naive, STL decomposition, 95% CI bands).
2. **Explorateur EDA Interactif (`web/exploration.html`)** — Live interactive analytical dashboard displaying all 7 visualizations from the *Cahier des charges* (+ payment methods) wired to the 500 real cleaned 2018 transactions with global filters, cross-filtering, Ramadan 2018 window, Morocco geo-map, STL, ACF/PACF, and a transaction-level inspector drawer + CSV export.

Success means the jury immediately grasps the statistical rigor, can click into any chart or model during Q&A without friction, and sees a cohesive, authoritative academic data-science presentation rather than a generic student template.

## Positioning

Interpretable, classical statistical time-series forecasting (`STL`, `Holt-Winters`, `SARIMA(p,d,q)(P,D,Q)₇`, `Ljung-Box`, `WAPE`) benchmarked against a `Seasonal Naive` baseline on 52 weeks of Moroccan e-commerce data — explicitly rejecting unjustified black-box deep learning (LSTM/Transformers) for a 1-year dataset.

## Operating Context

- **Language:** French throughout both `web/index.html` and `web/exploration.html` (including UI labels, chart titles, tooltips, methodology explanations, and scope statements).
- **Deployment:** Static HTML/CSS/JS files in `web/` mirrored verbatim to `docs/` for GitHub Pages (`https://houssamslk.dev/morocco-ecommerce-demand-forecasting-2018/`). Must also work cleanly when opened locally or served via static HTTP.
- **Data & Libraries:** `exploration.html` embeds the 500 cleaned 2018 transactions inline and renders live interactive charts with Plotly.js (`plotly-2.35.2.min.js`). `index.html` renders its interactive forecasting workbench with custom SVG + vanilla JS.

## Capabilities and Constraints

- Preserve 100% of existing interactive functionality:
  - `index.html`: category selector, model selector (SARIMA / Holt-Winters / Seasonal Naive), view toggle (28-day forecast / STL decomposition), 95% CI toggle, validation metrics panel (MAE, RMSE, WAPE, Ljung-Box p-value), interactive 6-stage pipeline explorer, tech stack, scope boundary (included vs. excluded), and team credits.
  - `exploration.html`: global filters (Catégorie, Région, Mode de paiement, Période 2018 including Ramadan, Sans outliers IQR, Filtrage croisé, Réinitialiser), active filter chips, 6 live KPIs, all 8 interactive Plotly charts (1. Évolution des ventes, 2. Effet jour de la semaine, 5b. Modes de paiement, 3. Top sous-catégories & Pareto 80/20, 4. Carte du Maroc & Villes, 5a. Rentabilité Ventes × Profit, 6. Décomposition STL m=7, 7. ACF & PACF), fullscreen modal expand, and slide-over transaction inspector drawer with search and CSV export.
- Explicitly label illustrative/pre-modeling demo data on `index.html` so the jury never mistakes simulator preview series for final fitted outputs.
- Keep `web/` and `docs/` synchronized.

## Brand Commitments

- **Project title:** Prévision de la demande e-commerce Maroc 2018
- **Team:** Zakaria Lembarki · Hossam Salek · Hassan Zaiti · Anas El Jabiri
- **Repository:** `https://github.com/SHoussam/morocco-ecommerce-demand-forecasting-2018`

## Evidence on Hand

- `data/clean/sales.csv` (500 cleaned 2018 Moroccan e-commerce transactions, embedded in `web/exploration.html`)
- `reports/` (static exported charts & `qualite_donnees.csv`)
- `notebooks/01_nettoyage.ipynb`, `notebooks/02_exploration.ipynb`
- `web/index.html`, `web/exploration.html`, `web/roadmap.html` (incumbent implementation)
- **Absences not to fabricate:** Do not invent final fitted SARIMA production accuracy claims on `index.html` beyond clearly labeled illustrative preview metrics; do not invent external partners, customers, or post-2018 data.

## Product Principles

1. **Statistical honesty first:** Every chart, metric, and preview badge distinguishes real cleaned 2018 data from illustrative simulation data.
2. **Jury-ready legibility:** High contrast, tabular numerals, clear units (MAD, unités, %), and uncluttered hierarchy suitable for both projector display and close laptop inspection.
3. **Interactive proof over static slides:** Clicking any bar, bubble, city, lag, or model updates live views smoothly so Q&A questions are answered directly in the interface.
4. **Methodological discipline:** Surface why classical time-series models (`m = 7`) beat black-box hype on 1 year of data.
