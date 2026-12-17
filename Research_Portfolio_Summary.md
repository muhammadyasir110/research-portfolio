---
title: Research Portfolio Summary — Muhammad Yasir
author: Muhammad Yasir
date: 17 December 2026
version: 1.0
evidence: retail-demand-forecasting-xai v0.6.0 (2f06db8); inventory-risk-optimization v0.6.0 (a3a7ce9)
---

# Muhammad Yasir — Research Portfolio Summary

MPhil Mathematics (completed), CASPAM, Bahauddin Zakariya University, Multan · CGPA 3.28/4.00
[yasirkhanmazari.vercel.app](https://yasirkhanmazari.vercel.app) · [github.com/muhammadyasir110](https://github.com/muhammadyasir110) · Version 1.0, 17 December 2026

## Research profile

I am a mathematician working on decisions under uncertainty. My MPhil thesis treated FMCG inventory planning as a constrained optimization problem. I then built two machine-learning projects that ask a follow-up question: when does a better or better-calibrated demand forecast actually lead to a better inventory decision? My interests are probabilistic forecasting, uncertainty quantification, mathematical optimization and explainable decision support.

## Academic foundation — MPhil thesis

**Artificial Bee Colony Optimization for FMCG Supply Chains** (CASPAM, BZU, 2024–2026)

- Inventory planning for many SKUs (order quantity, safety stock and the resulting reorder point) formulated as a cost-minimization problem. The SKUs share warehouse capacity and a purchasing budget, and each must meet a service level.
- An improved Artificial Bee Colony algorithm with feasibility repair and multi-coordinate moves, compared with the classical per-SKU EOQ–reorder-point policy on two 30-SKU datasets.
- Relevance: constrained resource allocation, metaheuristic search where exact methods are hard to apply, and the link between an optimization model and the decisions a planner makes. The study is computational, not a deployed system.

## Project 1 — Explainable Multi-Horizon Retail Demand Forecasting

**Problem and setup.** Forecast daily sales of 1,782 store × product-family series (Corporación Favorita, Ecuador; Kaggle) 1–16 days ahead. Evaluation uses a leakage-tested 4-fold rolling-origin backtest and one final test window (31 Jul–15 Aug 2017) that was fixed in advance, never used for model selection, and evaluated once.

**Models.** Seasonal and moving-average baselines, ETS, Ridge, Random Forest, global XGBoost and a Temporal CNN. Uncertainty: quantile models and a conformal-recalibration study. Explanations: SHAP.

| Verified result (real data) | Value |
|---|---|
| Backtest WAPE, mean ± SD over 4 folds | XGBoost 0.123 ± 0.007; seasonal 4-week moving average 0.143 ± 0.010 |
| Paired difference, pooled folds | −0.020, 95% CI −0.036 to −0.005 (bootstrap over stores, families and dates) |
| Final test, evaluated once | 0.143 vs 0.176; difference −0.033, 95% CI −0.057 to −0.010 |
| 80% quantile intervals | over-cover: 86.4% (folds 2–4), 84.6% (final test) |

**Negative and limiting results, reported in full.**

- Per-fold superiority is not established (three of four fold intervals include zero), and the gain over Random Forest is small (−0.0065).
- During the April 2016 earthquake window XGBoost was worse than the seasonal baseline (0.290 vs 0.253; one window, preliminary).
- On 65 very sparse series it was much worse (WAPE difference +1.44).
- No conformal variant improved the interval score materially.
- A Temporal CNN was rejected by a rule fixed in advance (0.163 vs 0.123).
- SHAP rankings are fold-stable, but they describe associations, not causes.
- The M5 replication is pending, because data access requires accepting the competition rules.

Repository: [github.com/muhammadyasir110/retail-demand-forecasting-xai](https://github.com/muhammadyasir110/retail-demand-forecasting-xai)

## Project 2 — Predictive Inventory Risk & Optimization under Demand Uncertainty

**Problem and setup.** Feed the Project 1 forecasts into a daily lost-sales inventory simulator. Compare static and forecast-aware replenishment rules, (s, nQ) and (R, S), at **equal achieved fill rate**, with common random numbers, ten lead-time seeds and deterministic, uniform and right-skewed lead times. A separate study tests stockout-risk classifiers against a days-of-cover heuristic.

**Data disclosure.** Demand is real (Favorita sales of 1,621 active series). **Inventory, orders, lead times, stockouts, costs and risk labels are simulated or assumed.** No figure below is an observed business saving.

| Simulated result | Value | Status |
|---|---|---|
| Forecast-aware vs static rule, fill 0.99, 3-day lead time | 37.9% less average inventory, 95% CI 25.8–45.3% | Verified (simulation) |
| Variable lead times, lead-time-aware rules (8 comparisons) | 13.4–24.1% less inventory; all intervals exclude zero | Verified (simulation) |
| Total simulated cost, first comparison | 20.1% lower, 95% CI 12.4–25.8%; assumed costs only | Verified (simulation) |
| XGBoost vs seasonal-MA forecasts in the same policy | 2–13% less inventory in point terms; most intervals include zero | Not established |
| Stockout classifier vs heuristic (PR-AUC) | +0.28 [0.16, 0.35] under static replenishment; no clear gain under forecast-aware replenishment | Verified (simulated labels) |
| Alert-triggered expediting | lower simulated cost in 1 of 4 settings | Not supported in general |

**What it suggests.** Much of the gain came from representing uncertainty correctly, especially lead-time uncertainty. Rules that ignored lead-time variability could not reach 0.98–0.99 fill. A sharper point forecast added little that could be distinguished from noise. All intervals resample stores, product families and weeks. An earlier, narrower interval (34.7–40.8%) treated correlated series as independent, and I withdrew it.

Repository: [github.com/muhammadyasir110/inventory-risk-optimization](https://github.com/muhammadyasir110/inventory-risk-optimization)

## Research direction

**Uncertainty-Aware and Explainable Learning for Constrained Decision-Making: Integrating Probabilistic Forecasting with Mathematical Optimization**

The projects point to questions I would like to study in a PhD:

1. **Accuracy vs decision quality.** Which properties of a predictive distribution — accuracy, calibration, sharpness — determine the cost and service of a downstream constrained decision? How should forecasts be evaluated for that purpose?
2. **Uncertainty under constraints.** How can calibrated uncertainty, including lead-time and other non-demand uncertainty, be carried into optimization with capacity, budget and service constraints, also when the problem is non-convex and solved by metaheuristics?
3. **Explanations of decisions, not only of forecasts.** How can a recommended order be explained in terms a planner can check, and how faithful are such explanations?
4. **Robustness under distribution shift.** How should forecasts and policies behave in shocks such as the earthquake window, where my model failed?

## Status and evidence

- Both projects are public at release v0.6.0, with claims registers, reproduction guides and reviewer packages.
- Author-side checks pass in a fresh clone (101 and 158 automated validation checks). This is the author's own reproduction, **not independent validation**, which is still pending.
- The work has not been peer-reviewed or published.
- The repositories are publicly viewable, with all rights reserved.

Portfolio: [yasirkhanmazari.vercel.app](https://yasirkhanmazari.vercel.app) · Research portfolio repository: [github.com/muhammadyasir110/research-portfolio](https://github.com/muhammadyasir110/research-portfolio)
