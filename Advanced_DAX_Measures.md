# Advanced DAX Measures — Aurelia Mercantile

Prerequisites: import the repository's CSVs, create the Customers and Products relationships, and create the Date table described in `DAX_Measures.md`. Create these as measures unless explicitly marked as a calculated column/table.

## Sales and profit comparisons
```dax
Sales YTD =
TOTALYTD([Total Sales], 'Date'[Date])

Profit YTD =
TOTALYTD([Total Profit], 'Date'[Date])

Sales QTD =
TOTALQTD([Total Sales], 'Date'[Date])

Sales MTD =
TOTALMTD([Total Sales], 'Date'[Date])

Orders YTD =
TOTALYTD([Total Orders], 'Date'[Date])

Sales Previous Month =
CALCULATE([Total Sales], DATEADD('Date'[Date], -1, MONTH))

Sales MoM Change =
[Total Sales] - [Sales Previous Month]

Sales MoM Growth % =
DIVIDE([Sales MoM Change], [Sales Previous Month])

Profit Margin Previous Year =
CALCULATE([Profit Margin %], SAMEPERIODLASTYEAR('Date'[Date]))
```

## Customer measures
```dax
Customer Count =
DISTINCTCOUNT(Customers[CustomerID])

Orders per Customer =
DIVIDE([Total Orders], [Customer Count])

Customer Sales Rank =
RANKX(
    ALLSELECTED(Customers[CustomerName]),
    [Total Sales],
    ,
    DESC,
    DENSE
)

Top 10 Customer Sales =
IF([Customer Sales Rank] <= 10, [Total Sales])
```

## Product measures
```dax
Product Count =
DISTINCTCOUNT(Products[ProductID])

Quantity per Order =
DIVIDE([Total Quantity], [Total Orders])

Product Sales Rank =
RANKX(
    ALLSELECTED(Products[ProductName]),
    [Total Sales],
    ,
    DESC,
    DENSE
)

Top 10 Product Sales =
IF([Product Sales Rank] <= 10, [Total Sales])

Sales Mix % =
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Products[Category]))
)
```

## Channel and discount analysis
```dax
Sales by Channel Share % =
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Sales[SalesChannel]))
)

Discounted Sales =
CALCULATE([Total Sales], Sales[Discount] > 0)

High Discount Orders =
CALCULATE(
    [Total Orders],
    FILTER(Sales, Sales[Discount] >= 0.20)
)

Average Profit per Unit =
DIVIDE([Total Profit], [Total Quantity])
```

## Dynamic titles
```dax
Selected Region Title =
"Sales Performance — " &
SELECTEDVALUE(Customers[Region], "All Regions")

Selected Period Title =
"Performance through " &
FORMAT(MAX('Date'[Date]), "dd MMM yyyy")
```

## Notes
- These measures respond to the current report filter context.
- `ALL(Products[Category])` removes the category filter while retaining other filters; change the denominator logic if the intended comparison differs.
- High Discount Orders counts distinct OrderIDs through the filter context. If an order can have multiple rows, confirm the desired rule before using it.
- Check time-intelligence measures with a complete Date table and a marked date table.
- Format percentage measures as Percentage and monetary measures as Indian Rupee.
