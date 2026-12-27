# Power Query M — Data Preparation

This guide matches the actual CSV headers in this repository. All three tables use synthetic data.

## Import and rename queries

In Power BI Desktop, import `Sales.csv`, `Customers.csv`, and `Products.csv` using **Home → Get data → Text/CSV**. Rename the queries exactly as shown below.

> In each query, replace the placeholder path with the full path to the downloaded CSV file. The sample paths below assume the files are in a folder named `data`.

## Sales

Actual columns: `OrderID`, `OrderDate`, `CustomerID`, `ProductID`, `Quantity`, `Sales`, `Profit`, `Discount`, `SalesChannel`.

```powerquery
let
    Source = Csv.Document(
        File.Contents("C:\\YourProject\\data\\Sales.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"OrderID", type text}, {"OrderDate", type date},
        {"CustomerID", type text}, {"ProductID", type text},
        {"Quantity", Int64.Type}, {"Sales", Currency.Type},
        {"Profit", Currency.Type}, {"Discount", Percentage.Type},
        {"SalesChannel", type text}
    }, "en-IN"),
    Trimmed = Table.TransformColumns(Types, {
        {"OrderID", Text.Trim, type text},
        {"CustomerID", Text.Trim, type text},
        {"ProductID", Text.Trim, type text},
        {"SalesChannel", Text.Trim, type text}
    })
in
    Trimmed
```

## Customers

Actual columns: `CustomerID`, `CustomerName`, `Segment`, `Region`, `City`.

```powerquery
let
    Source = Csv.Document(
        File.Contents("C:\\YourProject\\data\\Customers.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"CustomerID", type text}, {"CustomerName", type text},
        {"Segment", type text}, {"Region", type text}, {"City", type text}
    }),
    Trimmed = Table.TransformColumns(Types, {
        {"CustomerID", Text.Trim, type text},
        {"CustomerName", Text.Trim, type text},
        {"Segment", Text.Trim, type text},
        {"Region", Text.Trim, type text},
        {"City", Text.Trim, type text}
    })
in
    Trimmed
```

## Products

Actual columns: `ProductID`, `ProductName`, `Category`, `SubCategory`, `UnitPrice`, `UnitCost`.

```powerquery
let
    Source = Csv.Document(
        File.Contents("C:\\YourProject\\data\\Products.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"ProductID", type text}, {"ProductName", type text},
        {"Category", type text}, {"SubCategory", type text},
        {"UnitPrice", Currency.Type}, {"UnitCost", Currency.Type}
    }),
    Trimmed = Table.TransformColumns(Types, {
        {"ProductID", Text.Trim, type text},
        {"ProductName", Text.Trim, type text},
        {"Category", Text.Trim, type text},
        {"SubCategory", Text.Trim, type text}
    })
in
    Trimmed
```

## Model relationships

Create these active relationships in Model view:

| One side | Many side | Cardinality |
|---|---|---|
| Customers[CustomerID] | Sales[CustomerID] | One-to-many |
| Products[ProductID] | Sales[ProductID] | One-to-many |

Use single-direction filtering from each dimension table into Sales. The IDs are text keys (for example, `C0001` and `P001`), not numbers.

## Validation checklist

- OrderDate is Date; Quantity is Whole Number.
- Sales, Profit, UnitPrice and UnitCost are numeric/currency.
- Discount is numeric. Format it as a percentage only if the stored values are fractions from 0 to 1.
- CustomerID and ProductID are Text in every related table.
- Confirm no blank keys and no unmatched fact-table keys.
- Confirm Sales has one row per OrderID if the intended grain is one order per row.
- Confirm both relationships are active and filter from dimensions to fact.

**Important:** This file documents the actual repository schema. Adjust only the local file paths when importing.
