# Implementation roadmap

## Phase 1 — Import and inspect

- [ ] Retrieve the upstream PBIX and presentation.
- [ ] Preserve the upstream MIT licence and attribution.
- [ ] Open the PBIX in Power BI Desktop.
- [ ] Record Power BI version, custom visuals, external dependencies, and source paths.
- [ ] Confirm whether all pages load and interactions work.

## Phase 2 — Understand the existing solution

- [ ] Inventory tables, columns, and table grain.
- [ ] Document relationships, cardinality, and filter direction.
- [ ] Review Power Query queries and transformations.
- [ ] Inventory all DAX measures and calculated columns.
- [ ] Trace each visual to its fields and measures.
- [ ] Reconcile key totals to the underlying data.

## Phase 3 — Improve the report

- [ ] Establish a consistent executive visual design system.
- [ ] Improve KPI hierarchy, comparison labels, and number formatting.
- [ ] Improve page navigation and filter reset behaviour.
- [ ] Add meaningful report-page tooltips and drill-through where they add value.
- [ ] Improve chart titles, axis labels, accessibility, and mobile/readability considerations.
- [ ] Review geographic visual dependencies and alternatives.
- [ ] Add only measures supported by the data and documented business definitions.

## Phase 4 — Document and publish

- [ ] Capture screenshots from the actual finished PBIX.
- [ ] Add a data dictionary and model diagram.
- [ ] Explain key DAX measures in plain language.
- [ ] Document assumptions, exclusions, and known limitations.
- [ ] Add verified business findings only after validation.
- [ ] Update this roadmap and README to reflect completed work.

## Definition of done

The report opens without broken sources, its key measures reconcile, filters and drill paths behave as documented, and the author can explain the data model, transformations, measures, visuals, and business implications.
