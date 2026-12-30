# Executive Sales Performance Dashboard

A Power BI portfolio project built around the AdventureWorks sales-performance case study. The repository is being developed into a documented, interview-ready analytics project with a clear audit trail of source material, original contributions, metric definitions, and validation.

> **Current status: foundation and source review.** The upstream Power BI report has been identified, but the PBIX has not yet been imported into this repository or independently tested. Do not treat the planned enhancements below as completed features.

## Project objective

Create an executive reporting experience that helps leadership understand:

- How revenue, orders, profit, and returns are performing.
- Which products and categories drive results.
- How performance differs by territory and geography.
- Which customer segments contribute most.
- Where management should investigate changes or underperformance.

## Upstream reference project

The starting reference is [AdventureWorks Sales Performance Dashboard Using Power BI](https://github.com/MohammedDrihmi/AdventureWorks-Sales-Performance-Dashboard-Using-Power-BI) by **Mohammed Drihmi**.

The upstream repository currently lists:
- `Adventure Works Project.pbix` — Power BI report.
- `AdventureWorks_Dashboard_PPT.pptx` — presentation.
- `README.md` — project and report documentation.
- `LICENSE` — MIT licence.

The upstream README describes four report pages (Executive Summary, Map, Product Detail, Customer Detail), a star-schema model, and 40+ DAX calculated columns/measures. These are upstream-reported details and will be verified against the PBIX before being represented as validated features here.

The upstream repository's MIT licence requires preservation of its copyright and permission notice in copies or substantial portions. See [LICENSE](https://github.com/MohammedDrihmi/AdventureWorks-Sales-Performance-Dashboard-Using-Power-BI/blob/main/LICENSE) and [ATTRIBUTION.md](docs/ATTRIBUTION.md).

## Planned report experience

1. **Executive Overview** — revenue, profit, orders, returns, period comparisons, and trend indicators.
2. **Sales Performance** — monthly/quarterly trends, category mix, and growth analysis.
3. **Geographic Performance** — territory and country comparisons with map-based exploration.
4. **Product Analysis** — category, subcategory, and product-level performance.
5. **Customer Insights** — customer segments, high-value customers, and contribution analysis.
6. **Returns & Profitability** — return-rate patterns, gross margin, and product/territory impact.

The final page count and visuals will depend on what the source model and data can accurately support.

## Planned improvements

- Refine the visual system: consistent typography, spacing, colour, page titles, and navigation.
- Improve executive KPI hierarchy and comparison context.
- Add clearly defined period-over-period and target measures only where valid source fields exist.
- Add report tooltips, drill-through paths, and accessible labels where useful.
- Review map configuration and custom-visual dependencies.
- Validate DAX against independently calculated sample totals.
- Document the model, Power Query steps, measures, assumptions, and limitations.
- Capture genuine screenshots from the tested PBIX.

## Repository structure

```text
executive-sales-performance-dashboard/
├── data/              # Only source/sample data that may legally be redistributed
├── docs/
│   ├── ATTRIBUTION.md
│   └── PROJECT-PLAN.md
├── report/            # PBIX and report-related assets (after import and validation)
├── screenshots/       # Genuine screenshots captured from the finished report
└── README.md
```

Folders and deliverables will be added as work is completed; this structure is a plan, not a claim that all files currently exist.

## Tools and concepts

- Power BI Desktop
- Power Query (M)
- DAX
- Dimensional modelling / star schema
- KPI design and data storytelling
- Interactive report design

## Validation checklist

- [ ] PBIX opens in Power BI Desktop without missing-file or source-path errors.
- [ ] All four upstream pages render and interactions work.
- [ ] Data model relationships and filter directions are inspected.
- [ ] Power Query source paths and transformations are documented.
- [ ] DAX measures are inventoried and their definitions understood.
- [ ] KPI totals reconcile to source data.
- [ ] Custom visuals and map dependencies are identified.
- [ ] New or changed measures are tested against sample calculations.
- [ ] Screenshots are captured from the actual validated report.

## Project integrity

This is an adapted learning and portfolio project based on an openly licensed upstream reference. The original creator and licence are credited. Any original changes made in this repository will be documented; upstream work will not be represented as independently created. Business findings will only be published after they have been checked against the report and data.

## Author

**Mayank** — [GitHub @Mayank422197](https://github.com/Mayank422197)
