# DAX Measures Documentation — Used Car Market Intelligence Dashboard

**Semantic Model:** `Used_Car_Market_Intelligence.SemanticModel` (`final_destination.tmdl`)  
**Source Table:** `final_destination` (`15,229` rows × `15` CSV columns + `6` Power Query helper columns)  
**Currency:** Indian Rupees (`₹`), confirmed from project documentation (`Car_Sale_Analysis/README.md`).

All measures dynamically respond to slicers, cross-filtering, and visual selections.

---

## Core KPI & Segment Measures

| Measure | Format | DAX Expression | Unfiltered CSV Value |
| :--- | :---: | :--- | :---: |
| **`Total Listings`** | `#,0` | `COUNTROWS(final_destination)` | `15,229` |
| **`Median Listing Price`** | `"₹"#,0` | `MEDIAN(final_destination[selling_price])` | `₹556,000` |
| **`Average Listing Price`** | `"₹"#,0` | `AVERAGE(final_destination[selling_price])` | `₹774,537.98` |
| **`Average Vehicle Age`** | `0.0` | `AVERAGE(final_destination[vehicle_age])` | `6.04` yrs |
| **`Average Mileage`** | `#,0` | `AVERAGE(final_destination[km_driven])` | `54,887.83` km |
| **`Median Mileage`** | `#,0` | `MEDIAN(final_destination[km_driven])` | `50,000` km |
| **`Total Models`** | `#,0` | `DISTINCTCOUNT(final_destination[model])` | `120` |
| **`Total Model Groups`** | `#,0` | `DISTINCTCOUNT(final_destination[model_grouped])` | `90` |
| **`Dealer Listings`** | `#,0` | `CALCULATE([Total Listings], final_destination[seller_type] = "Dealer")` | `9,446` |
| **`Individual Listings`** | `#,0` | `CALCULATE([Total Listings], final_destination[seller_type] = "Individual")` | `5,610` |
| **`Trustmark Dealer Listings`** | `#,0` | `CALCULATE([Total Listings], final_destination[seller_type] = "Trustmark Dealer")` | `173` |
| **`Automatic Listings`** | `#,0` | `CALCULATE([Total Listings], final_destination[transmission_type] = "Automatic")` | `3,146` |
| **`Manual Listings`** | `#,0` | `CALCULATE([Total Listings], final_destination[transmission_type] = "Manual")` | `12,083` |

---

## Analytical & Dynamic Insight Measures

### `YoY Price Change %` (`+0.0%;-0.0%;0.0%`)
Compares the current `vehicle_age` median listing price against `vehicle_age - 1` within the active filter context (respects all slicers while removing only the single-age filter to look up the prior age).

```dax
YoY Price Change % =
VAR CurrAge = SELECTEDVALUE(final_destination[vehicle_age])
VAR CurrMed = [Median Listing Price]
VAR PrevMed =
    CALCULATE(
        [Median Listing Price],
        REMOVEFILTERS(final_destination[vehicle_age]),
        final_destination[vehicle_age] = CurrAge - 1
    )
RETURN
    IF(
        NOT ISBLANK(CurrAge) && NOT ISBLANK(PrevMed) && PrevMed > 0,
        DIVIDE(CurrMed - PrevMed, PrevMed)
    )
```

### `Age 25 Anomaly Summary`
Dynamically reports sample count, median price, and median odometer mileage for `vehicle_age = 25` under active slicers, flagging the low-sample observation (`n = 1 < 30`) without deleting it.

### `Insight Top Category`, `Insight Top Transmission`, `Insight Price Characteristics`
Three dynamic text measures on Page 1 (`Home`) that recalculate leading mapped body type (excluding `"Unknown"` while reporting the `"Unknown"` count), dominant transmission share, and Median vs. Mean & Min–Max price range whenever users filter or cross-filter.

---

## Advanced Interactivity Measures & Tables (Upgrade)

- **Disconnected Parameter Table:** `Metric Selector` (`Metric Selector.tmdl`, `4` choices: `Median Listing Price`, `Average Listing Price`, `Total Listings`, `Average Mileage`).
- **`Selected Comparison Value`:** `SWITCH` measure dynamically returning the chosen metric from `Metric Selector` (defaults to `Median Listing Price`).
- **Dynamic Chart Title Measures (`7` dynamic bindings across Pages 1–4 + Drill-Through + Tooltip):**
  - `Title Dynamic Body Type`
  - `Title Dynamic Top Models`
  - `Title Dynamic Seller Price`
  - `Title Dynamic Body Price`
  - `Title Dynamic Age Curve`
  - `Title Selected Segment`
  - `Tooltip Header`
