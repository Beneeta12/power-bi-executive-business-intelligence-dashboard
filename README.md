# Aurelia Mercantile — Power BI Executive Business Intelligence Dashboard

An end-to-end Power BI portfolio project for a fictional multi-channel retailer. The goal is to turn transaction-level data into an executive view of revenue, profitability, customer segments, product performance and regional trends.

## Business questions
- How are sales and profit trending over time?
- Which regions, product categories and products contribute most to revenue and profit?
- Which customer segments and sales channels perform best?
- How do discounts relate to profitability?
- Where should management focus to improve performance?

## Dataset
| File | Description |
|---|---|
| `Sales.csv` | 1,800 transaction lines covering 2023–2025 |
| `Customers.csv` | 250 customer records with segment and geography |
| `Products.csv` | 15 products with category, subcategory, price and cost |
| `Data_Dictionary.csv` | Field definitions and business descriptions |

All records are synthetic and generated for this portfolio project. Monetary values are in Indian rupees (INR). The dataset is designed for analysis and does not represent a real company or real customers.

## Data model
Build a star schema in Power BI:
- `Customers[CustomerID]` (1) → (*) `Sales[CustomerID]`
- `Products[ProductID]` (1) → (*) `Sales[ProductID]`
- `Date[Date]` (1) → (*) `Sales[OrderDate]`

Use single-direction filtering from dimension tables to the Sales fact table. Mark the Date table as the model's date table.

## Dashboard plan
1. **Executive Overview:** Total Sales, Total Profit, Total Orders, Profit Margin, monthly sales trend.
2. **Sales & Profitability:** monthly/yearly performance, discount analysis, profit margin by category.
3. **Customer & Regional Analysis:** segment contribution, regional performance, city breakdown.
4. **Product & Channel Analysis:** category/subcategory/product performance and channel mix.

Recommended slicers: date, region, category, customer segment and sales channel.

## Core DAX measures
```dax
Total Sales = SUM(Sales[Sales])

Total Profit = SUM(Sales[Profit])

Total Orders = DISTINCTCOUNT(Sales[OrderID])

Total Quantity = SUM(Sales[Quantity])

Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)

Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)

Average Discount = AVERAGE(Sales[Discount])
```

## Tools
- Microsoft Power BI Desktop
- Power Query (data preparation)
- DAX (measures and calculated date table)
- CSV source data

## Project status
Dataset and documentation are prepared. The Power BI model, report pages, visuals and validated business insights are completed in Power BI Desktop as the next implementation stage. Screenshots and the final `.pbix` file can be added after the report is built.

## Repository structure
```
.
├── Sales.csv
├── Customers.csv
├── Products.csv
├── Data_Dictionary.csv
├── DAX_Measures.md
└── README.md
```
