# Used Car Market Business Insights (`CDS-77`)

**Generated directly from validated `CDS-76` analysis outputs** (`15,229` used-car listings across `15` features, currency: INR `₹`).

> **Scope Note:** Figures reflect asking prices on online listings at one snapshot in time—not final transaction prices or dealer profit margins.

---

## 1. At-a-Glance Market Snapshot

- **Typical (Median) Listing Price:** ₹5.56 Lakh (₹556,000)
- **Average Listing Price:** ₹7.75 Lakh *(pulled upward by luxury vehicles up to ₹395.00 Lakh)*
- **Typical Vehicle Age & Usage:** `6` years old, `50,000 km` driven

---

## 2. Four Core Business Insights

### 1. Vehicles lose roughly 10.6% of listing value per year when comparing similar models and specs.
Across reliable age groups (ages 1-15, 15,161 cars), median prices drop noticeably at Year 5 (₹6.00 Lakh, -13.7%), level off at ₹0.50 Lakh/year during Ages 6-9 (₹5.50 Lakh to ₹4.00 Lakh), and drop sharpest at Year 15 (₹1.43 Lakh, -25.0%).

### 2. Both unusual price jumps (Age 2 vs. Age 1 and Age 25) reflect sample or data-entry effects, not rising car values.
The Age-25 spike (₹10.00 Lakh) comes from 1 single BMW Series 320d record (while all other 151 BMW 3 Series cars are age 13 or younger). For Age 1 (n=220) vs. Age 2 (n=1134), matching identical models and specs narrows the +9.1% median gap to +0.29% (p=0.860).

### 3. Automatics add ~9.6% to 16.8% to comparable vehicles (far below raw averages).
Raw Automatic vs. Manual medians look up to +114.3% higher in Sedans mainly because Automatics are concentrated in luxury trims and larger engines. Holding specs and model constant shows adjusted Automatic premiums of Sedan +16.8%, SUV +14.8%, Hatchback +13.9%, MUV +9.6%.

### 4. Dealers list +15.69% (+₹80,000) higher overall, or +5.66% for equivalent cars.
Dealers (9,446 listings, median ₹5.90 Lakh) stock 27.0% Automatics vs. 10.1% for Individuals (5,610 listings, median ₹5.10 Lakh). Trustmark Dealers (173 listings) focus on newer, lower-mileage stock (median 4 yrs, 28,810 km).

---

## 3. Recommended Business Actions

| Stakeholder | Recommended Action | Why It Matters |
| :--- | :--- | :--- |
| **Used-Car Dealership Pricing & Trade-In Teams** | Apply segment-specific Automatic premiums (+10% to +17%) instead of raw category averages. | Avoid overpaying for Automatic trade-ins when raw segment medians are inflated by luxury trims. |
| **Inventory Managers** | Target 6-9 year cars for stable holding value and turn 9-10+ year stock early. | Annual depreciation stabilizes around ₹0.50 Lakh/year at Ages 6-9 before accelerating sharply between Ages 10 and 15. |
| **Showroom Sales Teams** | Justify the ~5.7% like-for-like Dealer listing difference with transparent value-adds. | Inspection certification, warranty options, and financing explain the modest gap over private listings (not pure profit margin). |
| **BI & Analytics Maintainers** | Enforce minimum sample guardrails (n >= 30) and flag unmapped 'Unknown' body types in dashboards. | Prevents single-row clerical anomalies (Age 25) and 34.9% unmapped body types from misleading stakeholders. |

---

## 4. Key Limitations to Keep in Mind

- Prices represent online asking/listing prices, not final negotiated sale prices or dealer acquisition costs.
- Cross-sectional snapshot: adjacent age groups reflect different listing mixes at one point in time rather than tracking identical vehicles over years.
- 5,317 listings (34.91%) have 'Unknown' body type.
- Service history, accident records, and city/state geography are not present in final_destination.csv.
