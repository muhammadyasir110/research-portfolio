# Research Portfolio — Muhammad Yasir

MPhil Mathematics (completed), CASPAM, Bahauddin Zakariya University, Multan · CGPA 3.28/4.00
Portfolio website: [yasirkhanmazari.vercel.app](https://yasirkhanmazari.vercel.app)

**Research Portfolio Summary (2 pages, PDF): [Research_Portfolio_Summary.pdf](Research_Portfolio_Summary.pdf)**. The editable source is [Research_Portfolio_Summary.md](Research_Portfolio_Summary.md).

This repository is the entry point to my research. It holds the summary document. The code and evidence stay in the two project repositories linked below.

## Research profile

I am a mathematician working on decisions under uncertainty. My MPhil thesis treated FMCG inventory planning as a constrained optimization problem. My two machine-learning projects ask when a better or better-calibrated demand forecast actually leads to a better inventory decision.

## MPhil research

**Artificial Bee Colony Optimization for FMCG Supply Chains** (2024–2026).

- Inventory planning for many SKUs (order quantity, safety stock, reorder point) formulated as a cost-minimization problem. The SKUs share warehouse capacity and a purchasing budget, and each has a service-level requirement.
- An improved Artificial Bee Colony algorithm with feasibility repair and multi-coordinate moves, compared with the classical EOQ–reorder-point policy on two 30-SKU datasets.
- The study is computational, not a deployed system.

## Project 1 — Explainable Multi-Horizon Retail Demand Forecasting

[github.com/muhammadyasir110/retail-demand-forecasting-xai](https://github.com/muhammadyasir110/retail-demand-forecasting-xai) · release v0.6.0

The project forecasts 1,782 Favorita store × family daily sales series 1–16 days ahead. It uses a leakage-tested rolling-origin backtest and a final test window that was evaluated once.

- Global XGBoost had a backtest WAPE of 0.123 against 0.143 for a seasonal moving average. The paired difference is −0.020 (95% CI −0.036 to −0.005), and on the final test the WAPE was 0.143 against 0.176.
- The failure cases are reported:
  - it was worse than the baseline during the April 2016 earthquake window;
  - it was much worse on very sparse series;
  - conformal recalibration brought no material gain;
  - a Temporal CNN was rejected.
- The M5 replication is pending.

## Project 2 — Predictive Inventory Risk & Optimization under Demand Uncertainty

[github.com/muhammadyasir110/inventory-risk-optimization](https://github.com/muhammadyasir110/inventory-risk-optimization) · release v0.6.0

The project links these forecasts to replenishment decisions in a lost-sales simulator and compares policies at equal achieved fill rate.

> **Simulation disclosure.** Demand is real (Favorita sales). Inventory, orders, lead times, stockouts, costs and risk labels are **simulated or assumed**. None of the results is an observed business saving.

- At fill rate 0.99 with a 3-day lead time, the forecast-aware rule held 37.9% less inventory than the static rule (95% CI 25.8–45.3%). Under variable lead times the reduction was 13.4–24.1% when lead-time uncertainty was modelled.
- Total simulated cost was 20.1% lower (95% CI 12.4–25.8%), under assumed cost parameters.
- The gain from XGBoost forecasts over seasonal-MA forecasts is not established.
- Stockout classifiers beat a heuristic only under static replenishment.

## Research direction

**Uncertainty-Aware and Explainable Learning for Constrained Decision-Making: Integrating Probabilistic Forecasting with Mathematical Optimization.**

The direction covers four questions:

- which forecast properties matter for decision quality;
- how to carry calibrated uncertainty into constrained optimization;
- how to explain decisions rather than only forecasts;
- how forecasts and decisions hold up under distribution shift.

## Status

- Both projects pass author-side validation in a fresh clone (101 and 158 checks).
- **Independent external validation is pending.** The author's own reproduction is not independent validation.
- The work has not been peer-reviewed or published.
- Every number above comes from the projects' claims registers (`docs/CLAIMS.md`) at release v0.6.0.

## Rights

All rights reserved. No licence is granted (see [NOTICE.md](NOTICE.md)). The repository is publicly viewable for academic review.
