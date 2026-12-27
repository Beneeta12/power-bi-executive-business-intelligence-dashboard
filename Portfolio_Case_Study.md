# Portfolio Case Study — Aurelia Mercantile Executive BI

## Project summary
Aurelia Mercantile is a demonstration retail business dataset used to build an executive business-intelligence report in Power BI. The project models sales transactions alongside customer and product dimensions and explores performance across time, geography, customer segments, product categories and sales channels.

## Business problem
Business leaders need a consistent way to monitor sales and profitability, identify which regions and categories contribute most, understand customer mix, and compare sales channels. The report is designed to consolidate these questions into an interactive multi-page dashboard.

## Data and model
The repository contains three synthetic CSV tables:
- **Sales:** transaction-level order date, customer and product keys, quantity, sales, profit, discount and sales channel.
- **Customers:** customer name, segment, region and city.
- **Products:** product name, category, subcategory, unit price and unit cost.

The intended model is a star schema with Sales as the fact table and Customers and Products as dimensions. A separate Date table supports time intelligence.

## Analytical questions
1. How are sales, profit, margin and order value changing over time?
2. Which regions and sales channels contribute most to revenue and profit?
3. Which customer segments and customers contribute most to sales?
4. Which product categories and products are strongest by sales and profitability?
5. How do discounts relate to profit performance?

## KPI definitions
- Total Sales: sum of Sales.
- Total Profit: sum of Profit.
- Profit Margin: Total Profit divided by Total Sales.
- Total Orders: distinct count of OrderID.
- Average Order Value: Total Sales divided by Total Orders.

## Tools and methods
Power BI Desktop, Power Query (M), DAX, CSV data modelling, data validation with Python/pandas, and GitHub for version control and project documentation.

## Deliverables
- Source CSV files and data dictionary.
- Power BI theme JSON.
- Power Query transformation guide.
- Core and advanced DAX measure libraries.
- Dashboard page blueprint.
- Python data-quality validation script.

## Limitations and transparency
All records are synthetic and created for portfolio demonstration. This project must not be represented as analysis of a real company's confidential or operational data. The GitHub repository contains the data and implementation assets; a completed Power BI Desktop `.pbix` report and screenshots are separate deliverables and should only be described as complete once they have actually been created and checked.

## Suggested interview explanation
“I designed a retail BI solution around a sales fact table and customer and product dimensions. I documented the transformation steps in Power Query, defined business KPIs in DAX, planned an executive overview with drill-down pages, and added Python checks to validate keys, dates, measures and dataset integrity. The goal was to make the analysis reproducible and the business metrics transparent.”
