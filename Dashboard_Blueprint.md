# Executive Dashboard Blueprint — Aurelia Mercantile

## Report objective
Give a leadership team a clear view of revenue, profitability, customer mix, product performance and sales-channel contribution across 2023–2025.

## Page 1 — Executive Overview
**Canvas:** 16:9, warm off-white background. Apply `PowerBI_Theme.json`.

### Top row — KPI cards
1. Total Sales (₹)
2. Total Profit (₹)
3. Profit Margin (%)
4. Total Orders
5. Average Order Value (₹)

### Middle row
- **Line chart:** Total Sales by Month (Date[Year-Month]); use a continuous chronological axis.
- **Clustered column chart:** Total Sales and Total Profit by Year.
- **Donut chart:** Total Sales by SalesChannel.

### Bottom row
- **Bar chart:** Total Sales by Region.
- **Bar chart:** Total Sales by Category.
- **Slicers:** Date range, Region, Segment, Category, SalesChannel.

## Page 2 — Sales & Profitability
- Monthly Sales and Profit trend.
- Sales vs Profit by Region.
- Profit Margin by Category.
- SalesChannel comparison: Sales, Profit, Orders.
- Detail matrix: Year, Region, Sales, Profit, Profit Margin, Orders.

## Page 3 — Customer Insights
- Sales by Segment.
- Sales by Region and Segment (stacked column).
- Top 10 customers by Sales (bar chart).
- Customer count and Sales per Customer cards.
- Customer detail table: CustomerName, Segment, Region, City, Sales, Profit, Orders.

## Page 4 — Product Performance
- Sales and Profit by Category.
- Top 10 Products by Sales.
- Product matrix: ProductName, Category, SubCategory, Sales, Profit, Quantity, Profit Margin.
- Scatter chart: Sales vs Profit by Product; size by Quantity.

## Layout and interaction standards
- Use ₹ with Indian number formatting (₹#,##0; negatives in brackets).
- Keep slicers aligned consistently across pages; sync Date and Region where appropriate.
- Use clear titles that answer a business question, not generic labels.
- Add report-page tooltips for product and region charts.
- Add a Reset Filters bookmark if practical.
- Keep a visible note: “Demonstration project using synthetic data.”
- Use accessible contrast and avoid relying on color alone.

## Build order
1. Load and validate the three CSVs.
2. Create Customers and Products one-to-many relationships to Sales.
3. Create and mark the Date table; relate Date[Date] to Sales[OrderDate].
4. Add measures from DAX_Measures.md and Advanced_DAX_Measures.md.
5. Build Page 1 first; then the three drill-down pages.
6. Test all slicers and cross-filtering; compare totals against source CSV calculations.
