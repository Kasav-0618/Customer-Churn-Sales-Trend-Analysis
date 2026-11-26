# Executive Business Brief: E-Commerce Sales Trends & Customer Retention Strategy

**Date:** November 2026  
**Audience:** Chief Commercial Officer (CCO) & VP of Marketing  
**Data Scope:** 16,000 transactions across 2023–2024 (Simulated E-Commerce Data)  
**Data Governance Note:** **Simulated / Synthetic Data Used.** To preserve customer privacy and comply with competition standards, this study uses mathematically realistic synthetic transaction logs modeled with power-law distributions.

---

## 1. Executive Summary & Core Metrics
Over the analyzed 22-month operating window, the store recorded **14,711 delivered orders** generating **$5,190,504 in Net Revenue** across **1,799 unique customers** (Average Order Value: **$352.83**).

| Performance Metric | Observed Value | Business Significance |
| :--- | :--- | :--- |
| **Total Net Sales** | **$5.19M** | Solid baseline revenue with pronounced holiday elasticity |
| **Average Order Value (AOV)** | **$352.83** | Driven by higher ticket electronics & home kitchen sets |
| **Pareto Concentration** | **Top 26.7% $\to$ 80.0% Revenue** | Severe revenue skew; high reliance on a core buyer cohort |
| **Active Customer Rate (<90d)** | **45.0% (810 accounts)** | Healthy current recurring base |
| **At-Risk Inactivity (90–180d)** | **18.2% (328 accounts)** | Immediate churn prevention target window |
| **Churned Customers (>180d)** | **36.7% (661 accounts)** | Substantial dormant revenue potential requiring re-activation |

---

## 2. Key Analytical Findings

### A. Seasonality & Category Drivers
- **Electronics & Home/Kitchen** generate over **65% of gross revenue**.
- **Q4 Surge (Nov–Dec):** Monthly sales consistently scale by **+28% to +35% MoM** during holiday campaigns compared to the mid-year summer plateau.
- **Payment Method Preferences:** Digital/Credit cards account for 65%+ of high-ticket items ($>500), while Cash on Delivery (COD) carries higher return/cancellation rates (7.4% vs 2.1% for cards).

### B. The Pareto Reality (80/20 Concentration)
- **Top 26.7% of customers generate 80% ($4.15M) of total revenue.**
- Losing a single top-decile customer costs on average **$4,200 to $8,500 in annual recurring gross merchandise value (GMV)**, whereas an occasional shopper accounts for under $250.

### C. Churn Vulnerability Profile
- **54.9% of all historical customers are either inactive (>180 days) or at-risk (90–180 days).**
- The steepest drop-off occurs between **Day 90 and Day 120** following the second purchase, indicating a post-onboarding retention cliff.

---

## 3. Actionable Business Recommendations

```
+---------------------------------------------------------------------------------------------------------+
|                                    Strategic Action Roadmap                                              |
+------------------------------------+-----------------------------------+--------------------------------+
| Priority 1: High-Yield             | Priority 2: Churn Mitigation      | Priority 3: Basket Expansion   |
| VIP Concierge & Loyalty Program    | Automated 90-Day Win-Back Trigger | Smart Bundling & Free Shipping |
+------------------------------------+-----------------------------------+--------------------------------+
| Target: Top 25% Pareto Segment     | Target: At-Risk Cohort (18.2%)    | Target: Occasional Shoppers    |
| - Dedicated VIP priority support   | - Personalized replenishment email| - $100 free-shipping threshold |
| - First-look access to electronics | - 10-15% margin-conscious promo   | - "Frequently Bought Together" |
| - Annualized GMV protection: $4M+  | - Recoverable Revenue: ~$380k     | - Projected AOV Lift: +8-12%   |
+------------------------------------+-----------------------------------+--------------------------------+
```

1. **Deploy Tiered VIP Retention (Top 26.7% Accounts):**
   - **Rationale:** Because 80% of revenue rests on 480 high-spending customers, customer success and marketing should focus retention investments disproportionately here.
   - **Action:** Establish a dedicated VIP loyalty tier featuring early-access sales, free expedited shipping, and direct priority support.

2. **Automate the 90-Day "At-Risk" Intervention:**
   - **Rationale:** 328 accounts (18.2%) have drifted beyond 90 days of silence. Re-engagement before day 180 has an estimated 3x higher conversion rate than win-backs on fully dormant buyers.
   - **Action:** Trigger automated personalized recommendations based on the customer's top historical category with a dynamic 10% coupon valid for 14 days.

3. **Incorporate Free-Shipping Threshold to Boost AOV:**
   - **Rationale:** Orders under $100 incur shipping friction. Raising free-shipping qualification to $100+ will encourage basket additions from low-frequency shoppers in Apparel & Home goods.

---

## 4. Submission Checklist & Repository Deliverables
- **Jupyter Notebook:** `ecommerce_churn_sales_analysis.ipynb` (End-to-end reproducible pipeline)
- **Standalone Python Script:** `analysis_pipeline.py` (CLI reproducible with chart exports)
- **Generated Visualizations:**
  1. `01_monthly_revenue_trend.png` (Monthly Revenue Trajectory)
  2. `02_category_revenue_contribution.png` (Category Performance)
  3. `03_pareto_revenue_distribution.png` (Pareto 80/20 Curve)
  4. `04_churn_status_breakdown.png` (Active vs At-Risk vs Churned)
- **Data Disclosure:** **Simulated E-Commerce Data** generated via Python (Numpy/Pandas) adhering to realistic e-commerce benchmarks.
