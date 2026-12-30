# Learning guide

Use this guide to study the included Power BI report in a deliberate order. The aim is to understand how the report works well enough to explain its design and analytical logic clearly.

## 1. Start with the report experience

- Open the PBIX in Power BI Desktop.
- Visit every report page.
- Identify the intended audience and the question each page answers.
- Test slicers, page navigation, drill-through, and tooltips.
- Note any visuals that fail to load or show unexpected results.

## 2. Inspect the data model

In Model view, record:

- Table names and their roles (fact, dimension, lookup, or helper).
- The grain of each fact table.
- Relationship columns and cardinality.
- Filter direction and active/inactive relationships.
- Date-table configuration.

Do not assume a star schema or a relationship is correct until you have inspected it in the PBIX.

## 3. Review Power Query

For each query, identify:

- The source and connection method.
- Data type changes and renaming.
- Filtering, merging, appending, and calculated columns.
- Steps that may affect row counts or data quality.

## 4. Understand DAX

For each important measure:

1. Read the complete DAX expression.
2. Identify the base columns and measures it depends on.
3. Explain the filter context in plain language.
4. Check how slicers and relationships affect the result.
5. Recalculate a small sample independently where possible.

Keep a measure inventory in your own notes. Do not publish a definition as verified until you have checked it in the file.

## 5. Connect the model to the visuals

Choose a few important visuals and trace:

- Which fields are used?
- Which measures drive the values?
- What filters are applied?
- What business question does the visual answer?
- What could a manager reasonably conclude from it?

## 6. Prepare to explain the project

Be ready to explain the report's audience, data model, transformation flow, important measures, filter behaviour, and limitations. Separate what the existing reference contains from what you personally inspected, verified, or added.

## Notes template

For each page, table, or measure, record:

- **Name:**
- **Purpose:**
- **Inputs / dependencies:**
- **Logic:**
- **Filters and context:**
- **Validation performed:**
- **Questions / limitations:**
