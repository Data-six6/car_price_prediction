# Data Source & Data Dictionary — Used Car Market Intelligence Dashboard

## 1. Data Source Information

- **Source File:** `C:\Users\USER\OneDrive - Cambodia Academy of Digital Technology\Car_Sale_Analysis\car_price_prediction\Car_Sale_Analysis\data\final_destination.csv`
- **Storage Mode:** Power BI Import Mode (original CSV is never modified)
- **Records:** `15,229` used-car listings (`0` missing values, `0` duplicate rows)
- **Currency Unit:** Indian Rupees (`₹`), where `1 Lakh = ₹100,000`
- **Analytical Scope Caveat:** Data represents cross-sectional online asking/listing prices at one snapshot in time—not completed transaction prices, dealer acquisition costs, or profit margins.

---

## 2. Source Columns (`15` Columns from `final_destination.csv`)

| Column Name | Power BI Type | Missing | Distinct | Description / Range |
| :--- | :---: | :---: | :---: | :--- |
| `model` | `string` | `0` | `120` | Raw vehicle model name (`i20`, `Swift Dzire`, `Swift`, etc.) |
| `model_grouped` | `string` | `0` | `90` | Grouped model dimension (retains high-volume models, groups rare tail models) |
| `vehicle_age` | `int64` | `0` | `24` | Age of vehicle in years (`0` to `29`; Age `25` has `n = 1` retained with anomaly warning) |
| `selling_price` | `int64` | `0` | `1086` | Asking listing price in INR (`₹40,000` to `₹39,500,000`; median `₹556,000`) |
| `km_driven` | `int64` | `0` | `3677` | Odometer distance in km (`100` to `830,000`; median `50,000`) |
| `seller_type` | `string` | `0` | `3` | `Dealer` (`9,446`), `Individual` (`5,610`), `Trustmark Dealer` (`173`) |
| `transmission_type` | `string` | `0` | `2` | `Manual` (`12,083`), `Automatic` (`3,146`) |
| `real_body_type` | `string` | `0` | `11` | Body category (`Hatchback`, `Sedan`, `SUV`, `MUV`, etc.; `5,317` marked `"Unknown"`) |
| `engine` | `int64` | `0` | `110` | Engine displacement in cc (`793` to `6,592`; median `1,248`) |
| `max_power` | `double` | `0` | `342` | Maximum engine power in bhp (`38.4` to `626.0`; median `88.5`) |
| `mileage` | `double` | `0` | `411` | Fuel efficiency in kmpl (`4.0` to `33.54`; median `19.67`) |
| `real_typical_owner_type` | `string` | `0` | `2` | Typical ownership category from enrichment |
| `real_avg_owner_count` | `double` | `0` | `33` | Average owner count (`1.0` to `1.75`) |
| `real_common_trim` | `string` | `0` | `84` | Common trim label from enrichment |
| `real_new_ex_showroom_price` | `double` | `0` | `89` | Pre-scaled index (`0.125`–`0.99`, not raw INR) |

---

## 3. Power Query Derived Helper Columns (`6` Non-Destructive M Columns)

| Column Name | Sort Key (Hidden) | Categories | Purpose |
| :--- | :--- | :--- | :--- |
| `Engine Capacity Tier` | `Engine Tier Sort` | `< 1,000 cc`, `1,000–1,499 cc`, `1,500–1,999 cc`, `2,000–2,499 cc`, `2,500+ cc` | Ordered engine pricing tiers on Page 3 |
| `Price Band` | `Price Band Sort` | `< ₹3L`, `₹3L–₹5L`, `₹5L–₹8L`, `₹8L–₹12L`, `₹12L–₹20L`, `₹20L+` | Ordered price distribution comparison on Page 4 |
| `Vehicle Age Group` | `Age Group Sort` | `0–2 yrs`, `3–5 yrs`, `6–9 yrs`, `10–15 yrs`, `16+ yrs (Low n)` | Cross-page age cohort slicing |
