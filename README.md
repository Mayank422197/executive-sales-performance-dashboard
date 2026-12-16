# Executive Sales Performance Dashboard

**Portfolio project** | **Power BI executive reporting project** | **Status: Planned**

## Executive Summary

An executive reporting solution planned to consolidate sales performance into a focused view of revenue trends, target attainment, regional contribution, and product performance.

> **Project status:** This repository currently documents the project scope and intended approach. The analysis/application, source data, results, and screenshots will be added as the work is completed. No findings or business impact are claimed at this stage.

## Business Context

Leadership teams need a consistent performance view that connects headline results with the dimensions behind them. Disconnected reports can make it difficult to identify where performance is changing and what requires follow-up.

## Analytical / Development Objectives

- Create a consistent sales reporting model.
- Define sales, target, variance, and growth measures where source fields permit.
- Compare performance by period, region, channel, and product.
- Design a concise report suitable for recurring management reviews.

## Key Business Questions

- What is the current sales performance for the selected period?
- How does actual sales compare with target?
- Which regions, channels, and products contribute most?
- How has performance changed against the previous comparable period?
- Where are the largest positive and negative variances?

## Tools & Technology

`Power BI`  |  `Power Query`  |  `DAX`  |  `Data modelling`  |  `Executive reporting`

## Methodology

- Inspect sales and target tables and confirm their respective grains.
- Prepare and standardise source data in Power Query.
- Create a model that supports consistent filtering across dimensions.
- Develop DAX measures for actuals, targets, variance, and time comparisons where valid.
- Build an executive overview with supporting detail pages and clear drill paths.

## KPI & Metric Framework

The following measures are proposed for the project. Final definitions will be aligned with the selected dataset, business rules, and available fields.

- Actual Sales: sum of the agreed sales amount field.
- Target Attainment: actual sales divided by target; handle missing or zero targets.
- Sales Variance: actual sales minus target.
- Variance %: sales variance divided by target, where target is non-zero.
- Period Growth: change against a comparable prior period, with the comparison period stated.

## Planned Deliverables

- Power Query preparation steps.
- Documented data model and DAX measure definitions.
- Executive overview and supporting sales analysis pages.
- KPI glossary and report usage notes.

## Quality Assurance & Validation

- Check source totals and target coverage.
- Validate date relationships and comparable-period logic.
- Test slicers, cross-filtering, and drill-through behaviour.
- Reconcile key measures with independently calculated samples.

## How the Work Can Support Decisions

- Prioritise management attention on material target gaps.
- Investigate the dimensions contributing to changes in performance.
- Use trend and contribution views to guide review discussions.

## Proposed Repository Structure

The structure below is a target organisation, not a claim that these files or folders already exist.

```
executive-sales-performance-dashboard/
|-- data/                 # Source/sample data (only where redistribution is permitted)
|-- analysis/             # Queries, notebooks, or analysis files
|-- outputs/              # Final reports, exports, or screenshots
|-- documentation/        # KPI definitions, data dictionary, and notes
|-- README.md
```

## Development Roadmap

- Confirm sales and target data structure.
- Prepare the model and KPI layer.
- Build the executive report and test interactions.
- Add verified insights and report screenshots after completion.

## Project Notes

- Dataset and source attribution will be documented when selected.
- Any assumptions, exclusions, and data-quality limitations will be stated.
- Results will be added only after they have been produced and validated.
- Sensitive or restricted data will not be committed to this public repository.

## Author

**Mayank**

- GitHub: [@Mayank422197](https://github.com/Mayank422197)
- Portfolio: [mayank422197.github.io](https://mayank422197.github.io/)

---

*This README will be updated as the project moves from planning to implementation and final analysis.*