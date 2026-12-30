# Executive Sales Performance Dashboard
## Project Report | Microsoft Power BI
**Business context:** Adventure Works — sales, product, customer and territory analytics

> Evidence note: This report is based on the project documentation and published project description. The PBIX has not been independently opened and audited while preparing this report. Technical details and numerical findings are reported as documented and should be validated against the PBIX and source data before being presented as independently verified.

## Table of Contents
1. Executive Summary
2. Business Context and Problem Statement
3. Project Objectives
4. Data Sources and Preparation
5. Data Model and Analytical Design
6. Dashboard Structure and Report Pages
7. DAX and Analytical Capabilities
8. Key Findings Reported in the Project Documentation
9. Tools and Skills Demonstrated
10. How to Use and Review the Project
11. Limitations and Verification Considerations
12. Conclusion
13. Appendix A — Interview Preparation Checklist
14. Appendix B — Reference Materials

## 1. Executive Summary
The Executive Sales Performance Dashboard is an interactive sales reporting solution for Adventure Works, a sample global manufacturing business focused on cycling equipment and accessories. It uses Microsoft Power BI Desktop to bring sales, returns, product, customer and geographic information into a multi-page analytical experience.

The documented workflow begins with flat CSV files, prepares and standardises data in Power Query, organises information into a relational model, and uses DAX calculations to support executive KPIs and detailed analysis. The report is organised into four documented pages: Executive Summary, Map, Product Detail and Customer Detail.

The solution is intended to help business users move from a high-level view of performance into geographic, product and customer detail.

## 2. Business Context and Problem Statement
Adventure Works is described as a global manufacturer of cycling equipment and accessories. Management needs a consistent view of commercial performance across revenue, profit, orders, returns, regions, products and customers.

The project documentation identifies the following reporting challenges:
- Performance information is spread across separate flat files rather than a consolidated analytical view.
- Leadership needs to monitor revenue, profit and returns together.
- Regional comparisons are required to understand where sales are generated.
- Product-level analysis is needed to identify categories and products that contribute to performance.
- Customer analysis is needed to understand value, segments and purchasing patterns.

The central objective is to convert source data into a navigable reporting solution that helps answer four questions: how is the business performing, where are results generated, which products contribute, and which customers drive value?

## 3. Project Objectives
- Provide an executive-level summary of key sales and operational indicators.
- Enable geographic comparison across sales territories, countries and continents.
- Support product-level investigation of sales, orders and returns.
- Provide customer-level views of revenue contribution and demographic groupings.
- Use reusable calculations and a consistent data model to support interactive analysis.
- Present analytical information in a format suitable for business review and management discussion.

## 4. Data Sources and Preparation
The project documentation summarises eight raw CSV files, while its detailed source table enumerates the following nine filenames. This discrepancy should be reconciled by inspecting the actual Power Query queries and source folder.

| Source file | Role described | Business content |
|---|---|---|
| Sales_Data_2020.csv | Fact | 2020 sales transaction records |
| Sales_Data_2021.csv | Fact | 2021 sales transaction records |
| Sales_Data_2022.csv | Fact | 2022 sales transaction records |
| Product_Lookup.csv | Dimension | Product SKU, name, cost and price |
| Customer_Lookup.csv | Dimension | Customer name and demographic attributes |
| Territory_Lookup.csv | Dimension | Region, country and continent |
| Product_Categories_Lookup.csv | Dimension | Product category hierarchy |
| Product_subCategories_Lookup.csv | Dimension | Product subcategory hierarchy |
| Returns_Data.csv | Fact | Return transactions by product and territory |

### 4.1 Power Query preparation
The project documentation states that Power Query was used to connect, clean and transform the source files. Described activities include:
- Standardising data types.
- Handling null or missing values.
- Removing duplicate records where appropriate.
- Renaming columns for consistency and readability.

These activities are described in the project documentation, not independently verified as a transformation log. A technical handover should list each query, source path, applied steps, row counts before and after transformations, and business rules used for missing or duplicate records.

## 5. Data Model and Analytical Design
The source documentation describes a star-schema model with one fact table and five dimension tables, connected through one-to-many relationships with single-direction filtering from dimensions to facts. This design separates measurable business events from descriptive attributes used to filter and group those events.

The repository summary and detailed source-file list are not fully aligned about the number of fact and dimension tables. The model should therefore be checked in Power BI Model view before a definitive schema diagram or table count is published.

Key items to inspect include the grain of each fact table, relationship keys and cardinality, active and inactive relationships, filter direction, date-table configuration, and whether category and subcategory information is stored in separate dimensions or combined in a hierarchy.

## 6. Dashboard Structure and Report Pages
### 6.1 Executive Summary
This page is documented as the primary management overview. It tracks revenue, profit, orders and return rate, with month-over-month comparisons, monthly targets and sparkline trends. Described visuals include KPI cards, a revenue trend line chart, orders by category, a product/order matrix, and date and KPI-type slicers.

**Business use:** Quickly identify performance direction, compare results with targets or prior periods, and select an area for deeper investigation.

### 6.2 Geographic Map
The map page is described as a geographic view of revenue distribution across active sales territories. A bubble map is scaled by revenue and can be filtered by continent and date. The documented map technology is ArcGIS Maps.

**Business use:** Compare territory contribution, identify concentration in key markets and explore how the geographic mix changes over time.

### 6.3 Product Detail
The product page is designed for product-level investigation. The documentation describes gauge visuals comparing current-month orders, revenue and returns against targets, supported by line and area charts for historical trends and a product selector.

**Business use:** Investigate which products contribute to sales, how performance changes over time and whether return activity requires attention.

### 6.4 Customer Detail
The customer page is described as a customer intelligence view. It includes revenue per customer, occupation and income-level breakdowns, a top-customer table, a revenue sparkline and field parameters for switching the selected metric.

**Business use:** Understand customer value distribution, compare customer groups and identify high-value customer relationships.

## 7. DAX and Analytical Capabilities
The project documentation reports more than 40 calculated columns and measures. It also lists time-intelligence calculations, conditional formatting and field parameters among the techniques used.

| Capability | Intended analytical purpose |
|---|---|
| KPI measures | Summarise revenue, profit, orders and return performance |
| Period comparisons | Support month-over-month and other time-based comparisons |
| Target comparisons | Show performance relative to monthly or product-level targets |
| Conditional formatting | Apply visual status cues based on calculated business logic |
| Field parameters | Allow users to switch the metric displayed in selected visuals |
| Sparklines and trends | Show direction and movement across time periods |

For each important measure, an interview-ready explanation should document the formula, base columns or measures, intended filter context, how date and dimension filters affect it, and a reconciliation check against source data.

## 8. Key Findings Reported in the Project Documentation
The following values are reproduced as reported in the source project documentation. They have not been independently recalculated for this report.

| Area | Finding reported in project documentation |
|---|---|
| Revenue mix | Bikes are reported to generate $23.6M, or 94.8% of total revenue, while representing 55% of total orders. |
| Geography | The USA is reported at $9.39M and Australia at $9.06M; together they account for more than 72% of revenue. |
| Returns | Overall return rate is reported as 2.17% against a 2.00% target. Accessories and Clothing are reported at 2.44% and 2.47%. |
| Target performance | Monthly revenue is reported to meet or exceed a $1.77M target in most periods, with growth of 107% from January 2020 to June 2022. |
| Customer value | The highest-revenue customer is reported at $15,999 versus an average customer value of $1,431. |
| Customer segments | Professionals and Skilled Manuals are reported to contribute 54% of total revenue. |

Potential management implications include monitoring revenue concentration in the Bikes category, reviewing return rates in Accessories and Clothing, understanding geographic dependence on the USA and Australia, and examining the distribution of value across customer segments. These are discussion points, not causal conclusions.

## 9. Tools and Skills Demonstrated
| Tool or skill | Role in the project |
|---|---|
| Power BI Desktop | Report authoring, modelling and interactive visualisation |
| Power Query (M) | Data connection, transformation and preparation |
| DAX | Measures, calculated columns, KPIs and time-based calculations |
| Dimensional modelling | Structuring fact and descriptive tables for analysis |
| Time intelligence | Comparing results across periods |
| Conditional formatting | Communicating metric status through visual rules |
| Field parameters | Allowing metric selection within report visuals |
| ArcGIS Maps | Geographic visualisation of territory-level performance |
| Data storytelling | Connecting report outputs to business questions and decisions |

## 10. How to Use and Review the Project
1. Install Microsoft Power BI Desktop.
2. Open the PBIX file from the repository's report folder.
3. Check whether the file opens without missing-source, credential or custom-visual warnings.
4. Visit each report page and test its slicers, selectors, navigation, tooltips and drill-through behaviour.
5. Open Power Query Editor and record each query, source path and transformation step.
6. Open Model view and document tables, keys, cardinalities and filter directions.
7. Review the DAX measures and trace important measures back to their source columns.
8. Reconcile selected totals and reported findings against the underlying data before using them in a presentation.

## 11. Limitations and Verification Considerations
- The report is based on repository documentation; the PBIX itself has not been independently audited while preparing this document.
- The documentation's high-level table count and detailed source-file list are not fully aligned and should be reconciled.
- Reported business figures should be checked against the PBIX and source data before being treated as verified.
- Map visuals may depend on ArcGIS or other custom visual services, which can behave differently across Power BI environments.
- Monthly targets, return-rate definitions, customer-value calculations and time-intelligence logic require review of their DAX definitions and filter context.
- CSV source files are described in the project documentation, but the repository's listed deliverables are the PBIX, presentation, README and licence. Confirm whether source data is embedded or externally required.

## 12. Conclusion
The Adventure Works Executive Sales Performance Dashboard is a multi-page Power BI reporting case study that brings together sales, returns, geography, product and customer analysis. Its documented workflow illustrates the core stages of a business intelligence solution: data preparation, relational modelling, DAX-based calculation and interactive reporting.

Its greatest learning value lies in understanding how business questions are translated into model design, measures and visuals. Before presenting detailed results in an interview, the report should be opened, its model and calculations inspected, and headline figures reconciled to the source data.

## Appendix A — Interview Preparation Checklist
Be prepared to explain the business problem and intended dashboard audience; describe the grain of the sales fact table and the role of each dimension; explain why a star schema is suitable; walk through important Power Query transformations; explain the logic and filter context of revenue, profit, orders and return-rate measures; describe period comparisons and targets; explain how slicers affect report pages; discuss reported findings and validation steps; and identify assumptions, limitations and custom-visual dependencies.

## Appendix B — Reference Materials
- Project repository: https://github.com/Mayank422197/executive-sales-performance-dashboard
- Power BI Desktop: https://www.microsoft.com/power-platform/products/power-bi/desktop

This report is a separate explanatory document and does not replace the Power BI report or its source data.

