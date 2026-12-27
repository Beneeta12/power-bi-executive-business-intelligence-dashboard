# Dashboard Preview — Verified Dataset Results

This file records the figures used in the portfolio dashboard preview generated from the repository CSV files.

## Source files
- `Sales.csv` — 1,800 transaction rows
- `Customers.csv` — 250 customer records
- `Products.csv` — 15 product records

The data was joined using `Sales[CustomerID] = Customers[CustomerID]` and `Sales[ProductID] = Products[ProductID]`.

## Executive KPIs

| KPI | Result |
|---|---:|
| Total Sales | ₹69,927,161.00 |
| Total Profit | ₹13,194,251.00 |
| Profit Margin | 18.87% |
| Distinct Orders | 1,800 |
| Total Quantity | 5,331 |
| Average Order Value | ₹38,848.42 |
| Average Discount | 12.67% |

## Sales breakdowns

### By year
| Year | Sales |
|---|---:|
| 2023 | ₹25,126,022.00 |
| 2024 | ₹23,433,460.00 |
| 2025 | ₹21,367,679.00 |

### By region
| Region | Sales |
|---|---:|
| Central | ₹18,019,985.50 |
| West | ₹15,940,037.00 |
| East | ₹14,489,571.50 |
| South | ₹12,145,438.00 |
| North | ₹9,332,129.00 |

### By category
| Category | Sales |
|---|---:|
| Technology | ₹43,580,511.00 |
| Furniture | ₹22,953,332.00 |
| Lifestyle | ₹3,393,318.00 |

### By channel
| Channel | Sales |
|---|---:|
| Retail Store | ₹23,958,347.50 |
| Online | ₹23,247,781.50 |
| Wholesale | ₹22,721,032.00 |

### By customer segment
| Segment | Sales |
|---|---:|
| Consumer | ₹25,554,862.50 |
| Small Business | ₹24,544,327.50 |
| Corporate | ₹19,827,971.00 |

## Important status note
The accompanying PNG is a **data-based dashboard preview**, not a screenshot captured from Power BI Desktop. It is useful as a visual reference for the planned Executive Overview page. The native Power BI report (`.pbix`) has not yet been created or validated in Power BI Desktop. Do not describe this preview as a completed Power BI report.
