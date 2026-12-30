# Repository and learning roadmap

This roadmap tracks work on the GitHub project and the understanding of the included Power BI reference. It does not imply that the report visuals or DAX have already been changed.

## Phase 1 — Repository quality

- [x] Organise the report assets under `report/`.
- [x] Add a clear project README and navigation links.
- [x] Document the upstream source and applicable licence.
- [x] Add a learning guide and changelog.
- [ ] Add genuine screenshots after opening the PBIX in Power BI Desktop.
- [ ] Add a data/model diagram after inspecting the actual PBIX.
- [ ] Add a release tag once the repository contents and documentation have been checked.

## Phase 2 — Understand the existing report

- [ ] Open the PBIX and confirm all pages load.
- [ ] Record Power BI version, custom visuals, external dependencies, and source paths.
- [ ] Inventory tables, columns, and table grain.
- [ ] Document relationships, cardinality, and filter direction.
- [ ] Review Power Query queries and transformations.
- [ ] Inventory DAX measures and calculated columns.
- [ ] Trace important visuals to their fields and measures.
- [ ] Reconcile selected totals against the underlying data.

## Phase 3 — Build independent understanding

- [ ] Explain the purpose of each report page in plain language.
- [ ] Explain key measures, their filters, and their business meaning.
- [ ] Record assumptions, limitations, and questions discovered during review.
- [ ] Write original analysis only after checking it against the report and data.
- [ ] Keep a clear record of any work independently completed in this repository.

## Phase 4 — Publish a credible portfolio repository

- [ ] Capture real screenshots from the report.
- [ ] Add verified documentation and a model diagram.
- [ ] Update the README status checklist.
- [ ] Review links, file paths, and repository structure.
- [ ] Create a versioned release with a concise summary.

## Definition of done

The repository is easy to navigate, the report opens without unresolved source issues, the key model components and measures can be explained, and any published findings are supported by checks against the underlying data.
