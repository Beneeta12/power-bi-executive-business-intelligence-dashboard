# Power Query M — Data Preparation

This guide prepares the three CSV tables in Power BI. The source files are synthetic and use INR.

## 1. Import the CSV files

In Power BI Desktop, use **Home → Get data → Text/CSV** and import:
- `Sales.csv`
- `Customers.csv`
- `Products.csv`

Rename the queries exactly to `Sales`, `Customers`, and `Products`.

## 2. Sales query

Open **Transform data → Advanced Editor** for the Sales query and use:

```powerquery
let
    Source = Csv.Document(
        File.Contents("Sales.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"OrderID", Int64.Type},
            {"OrderDate", type date},
            {"CustomerID", Int64.Type},
            {"ProductID", Int64.Type},
            {"Quantity", Int64.Type},
            {"UnitPrice", Currency.Type},
            {"Discount", type number},
            {"Sales", Currency.Type},
            {"Profit", Currency.Type},
            {"SalesChannel", type text}
        },
        "en-IN"
    ),
    TrimmedText = Table.TransformColumns(
        ChangedTypes,
        {{"SalesChannel", Text.Trim, type text}}
    )
in
    TrimmedText
```

If Power BI cannot locate the file with the relative path, use the full local path to `Sales.csv` in `File.Contents`.

## 3. Customers query

Set the Customers query types as follows:

```powerquery
let
    Source = Csv.Document(
        File.Contents("Customers.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"CustomerID", Int64.Type},
            {"CustomerName", type text},
            {"Gender", type text},
            {"Age", Int64.Type},
            {"City", type text},
            {"Region", type text},
            {"CustomerSegment", type text}
        },
        "en-IN"
    ),
    TrimmedText = Table.TransformColumns(
        ChangedTypes,
        {
            {"CustomerName", Text.Trim, type text},
            {"City", Text.Trim, type text},
            {"Region", Text.Trim, type text},
            {"CustomerSegment", Text.Trim, type text}
        }
    )
in
    TrimmedText
```

## 4. Products query

```powerquery
let
    Source = Csv.Document(
        File.Contents("Products.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"ProductID", Int64.Type},
            {"ProductName", type text},
            {"Category", type text},
            {"SubCategory", type text},
            {"UnitCost", Currency.Type},
            {"UnitPrice", Currency.Type}
        },
        "en-IN"
    ),
    TrimmedText = Table.TransformColumns(
        ChangedTypes,
        {
            {"ProductName", Text.Trim, type text},
            {"Category", Text.Trim, type text},
            {"SubCategory", Text.Trim, type text}
        }
    )
in
    TrimmedText
```

## 5. Model relationships

Create these relationships in **Model view**:

| One side | Many side | Cardinality |
|---|---|---|
| Customers[CustomerID] | Sales[CustomerID] | One-to-many |
| Products[ProductID] | Sales[ProductID] | One-to-many |

Use single-direction filtering from Customers and Products to Sales. Keep the dimension tables on the one side.

## 6. Validation checklist

- Confirm each ID column has the Whole Number data type.
- Confirm OrderDate is Date, not Text.
- Confirm UnitPrice, Sales, Profit, UnitCost are numeric/currency.
- Check that CustomerID and ProductID in Sales have matching dimension records.
- Check that Sales and Profit do not contain unexpected nulls.
- Confirm the model has exactly the two relationships above before building visuals.

**Note:** These are source-preparation instructions. The queries must be adapted to the local file paths selected in Power BI Desktop.
