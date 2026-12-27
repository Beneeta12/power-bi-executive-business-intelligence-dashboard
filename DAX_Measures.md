# DAX Measures — Aurelia Mercantile

Create these measures in Power BI (Modeling → New measure). Table and column names must match the imported CSV tables.

## Core KPIs
```dax
Total Sales = SUM(Sales[Sales])

Total Profit = SUM(Sales[Profit])

Total Orders = DISTINCTCOUNT(Sales[OrderID])

Total Quantity = SUM(Sales[Quantity])

Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)

Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)

Average Discount = AVERAGE(Sales[Discount])
```

Format Total Sales, Total Profit and Average Order Value as currency (₹); Profit Margin % and Average Discount as percentages.

## Date table
Create a calculated table:
```dax
Date =
ADDCOLUMNS(
    CALENDAR(MIN(Sales[OrderDate]), MAX(Sales[OrderDate])),
    "Year", YEAR([Date]),
    "Month Number", MONTH([Date]),
    "Month", FORMAT([Date], "MMM"),
    "Year-Month", FORMAT([Date], "YYYY-MM"),
    "Quarter", "Q" & FORMAT([Date], "Q")
)
```
Sort Date[Month] by Date[Month Number], and sort Year-Month chronologically. Mark Date as the date table using Date[Date].

## Time intelligence
After creating the Date relationship:
```dax
Sales Previous Year =
CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Date'[Date]))

Sales YoY Change =
[Total Sales] - [Sales Previous Year]

Sales YoY Growth % =
DIVIDE([Sales YoY Change], [Sales Previous Year], 0)

Profit Previous Year =
CALCULATE([Total Profit], SAMEPERIODLASTYEAR('Date'[Date]))

Profit YoY Growth % =
DIVIDE([Total Profit] - [Profit Previous Year], [Profit Previous Year], 0)
```

## Analysis measures
```dax
Sales per Customer =
DIVIDE([Total Sales], DISTINCTCOUNT(Customers[CustomerID]), 0)

Profit per Order =
DIVIDE([Total Profit], [Total Orders], 0)
```

## Validation notes
- Confirm Sales[OrderDate] has the Date data type before creating the Date relationship.
- Confirm Sales[Sales], Sales[Profit], Sales[Discount] and Sales[Quantity] have numeric data types.
- The provided dataset contains synthetic records; treat results as a demonstration, not real business performance.
