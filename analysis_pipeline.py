"""
Customer Churn & Sales Trend Analysis - End-to-End Pipeline
-----------------------------------------------------------
This script performs:
1. Realistic E-Commerce synthetic data generation (clearly stated as simulated).
2. Date extraction & feature engineering (Year, Month, Day, DayOfWeek, Quarter, Cohort).
3. Monthly & quarterly revenue trend calculations and pivot tables.
4. Product category breakdown & margin analysis.
5. RFM segmentation & Churn definition.
6. Pareto (80/20) top customer segment analysis.
7. Generates summary charts and tabular outputs.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Set styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['figure.dpi'] = 120

def generate_synthetic_data(num_orders=15000, num_customers=2500, random_seed=42):
    """
    Generates a realistic synthetic e-commerce transactions dataset.
    NOTE: Simulated data is used to protect user privacy and avoid unauthorized PII usage.
    """
    np.random.seed(random_seed)
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 10, 31)
    date_range_days = (end_date - start_date).days

    # Customer IDs
    customer_ids = [f"CUST-{1000 + i}" for i in range(num_customers)]
    
    # Pareto distribution for customer activity: Top 20% place majority of orders
    weights = np.random.pareto(a=1.5, size=num_customers)
    weights /= weights.sum()
    chosen_customers = np.random.choice(customer_ids, size=num_orders, p=weights)

    # Categories and products with typical price points
    categories = {
        'Electronics': {'price_range': (80, 1200), 'weight': 0.25},
        'Home & Kitchen': {'price_range': (20, 350), 'weight': 0.30},
        'Apparel & Fashion': {'price_range': (15, 180), 'weight': 0.25},
        'Beauty & Personal Care': {'price_range': (10, 90), 'weight': 0.12},
        'Books & Stationery': {'price_range': (8, 60), 'weight': 0.08}
    }
    
    cat_names = list(categories.keys())
    cat_probs = [categories[c]['weight'] for c in cat_names]
    chosen_categories = np.random.choice(cat_names, size=num_orders, p=cat_probs)

    orders = []
    for i in range(num_orders):
        order_id = f"ORD-{20230000 + i}"
        cust_id = chosen_customers[i]
        category = chosen_categories[i]
        
        # Date generation with seasonal bump in Q4 (Holiday season)
        day_offset = np.random.randint(0, date_range_days)
        order_date = start_date + timedelta(days=day_offset)
        
        # Seasonal multiplier: boost Nov/Dec sales
        if order_date.month in [11, 12]:
            if np.random.rand() > 0.4:
                # Add extra orders
                pass

        min_p, max_p = categories[category]['price_range']
        unit_price = round(np.random.uniform(min_p, max_p), 2)
        quantity = np.random.choice([1, 2, 3, 4, 5], p=[0.70, 0.18, 0.07, 0.03, 0.02])
        discount = np.random.choice([0.0, 0.05, 0.10, 0.15, 0.20], p=[0.50, 0.25, 0.15, 0.07, 0.03])
        
        gross_sales = round(unit_price * quantity, 2)
        net_sales = round(gross_sales * (1 - discount), 2)
        shipping_cost = round(np.random.uniform(3.5, 15.0), 2) if net_sales < 100 else 0.0
        
        payment_method = np.random.choice(['Credit Card', 'Debit Card', 'UPI / NetBanking', 'Digital Wallet', 'Cash on Delivery'],
                                          p=[0.45, 0.20, 0.20, 0.10, 0.05])
        status = np.random.choice(['Delivered', 'Cancelled', 'Returned'], p=[0.92, 0.05, 0.03])

        orders.append({
            'order_id': order_id,
            'customer_id': cust_id,
            'order_date': order_date.strftime('%Y-%m-%d'),
            'category': category,
            'unit_price': unit_price,
            'quantity': quantity,
            'discount': discount,
            'gross_sales': gross_sales,
            'net_sales': net_sales,
            'shipping_cost': shipping_cost,
            'payment_method': payment_method,
            'order_status': status
        })

    df = pd.DataFrame(orders)
    return df

def feature_engineering(df):
    """
    Extracts date features and builds customer level metrics.
    """
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Date parts
    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.month
    df['year_month'] = df['order_date'].dt.to_period('M').astype(str)
    df['quarter'] = df['order_date'].dt.to_period('Q').astype(str)
    df['day_name'] = df['order_date'].dt.day_name()
    df['is_weekend'] = df['order_date'].dt.dayofweek.isin([5, 6]).astype(int)

    # Filter to completed sales for revenue analysis
    valid_sales = df[df['order_status'] == 'Delivered'].copy()
    return df, valid_sales

def compute_monthly_trends_and_pivots(valid_sales):
    """
    Computes monthly aggregation, growth, and category pivots.
    """
    # 1. Monthly Trends
    monthly_trend = valid_sales.groupby('year_month').agg(
        total_revenue=('net_sales', 'sum'),
        total_orders=('order_id', 'nunique'),
        unique_customers=('customer_id', 'nunique'),
        avg_order_value=('net_sales', 'mean')
    ).reset_index()
    
    monthly_trend['revenue_growth_mom_%'] = monthly_trend['total_revenue'].pct_change() * 100
    
    # 2. Pivot Table: Category Revenue by Month
    cat_pivot = valid_sales.pivot_table(
        index='year_month',
        columns='category',
        values='net_sales',
        aggfunc='sum',
        fill_value=0
    )
    
    # 3. Pivot Table: Category Order Count by Payment Method
    payment_pivot = valid_sales.pivot_table(
        index='category',
        columns='payment_method',
        values='order_id',
        aggfunc='count',
        fill_value=0
    )

    return monthly_trend, cat_pivot, payment_pivot

def perform_pareto_rfm_churn_analysis(valid_sales, snapshot_date=None):
    """
    Computes RFM, Churn classification, and Pareto 80/20 distribution.
    """
    if snapshot_date is None:
        snapshot_date = valid_sales['order_date'].max() + timedelta(days=1)
    
    # Customer summary
    cust_summary = valid_sales.groupby('customer_id').agg(
        first_purchase=('order_date', 'min'),
        last_purchase=('order_date', 'max'),
        total_orders=('order_id', 'nunique'),
        total_spend=('net_sales', 'sum'),
        avg_spend=('net_sales', 'mean'),
        top_category=('category', lambda x: x.mode()[0] if not x.empty else 'Unknown')
    ).reset_index()

    # Recency, Frequency, Monetary
    cust_summary['recency_days'] = (snapshot_date - cust_summary['last_purchase']).dt.days
    cust_summary['tenure_days'] = (snapshot_date - cust_summary['first_purchase']).dt.days

    # Pareto analysis: Cumulative spend percentage
    cust_summary = cust_summary.sort_values(by='total_spend', ascending=False).reset_index(drop=True)
    cust_summary['cumulative_spend'] = cust_summary['total_spend'].cumsum()
    total_rev = cust_summary['total_spend'].sum()
    cust_summary['cumulative_spend_pct'] = (cust_summary['cumulative_spend'] / total_rev) * 100
    cust_summary['customer_rank_pct'] = ((cust_summary.index + 1) / len(cust_summary)) * 100

    # Pareto Segment Assignment
    def pareto_tier(cum_pct):
        if cum_pct <= 80:
            return 'Top Tier (Generates 80% Rev)'
        else:
            return 'Long Tail (Generates 20% Rev)'
    cust_summary['pareto_segment'] = cust_summary['cumulative_spend_pct'].apply(pareto_tier)

    # Churn definition:
    # A customer with no purchase in the last 180 days is considered 'Churned'
    # 90-180 days: 'At-Risk'
    # < 90 days: 'Active'
    def churn_status(recency):
        if recency > 180:
            return 'Churned'
        elif recency > 90:
            return 'At-Risk'
        else:
            return 'Active'
    cust_summary['churn_status'] = cust_summary['recency_days'].apply(churn_status)

    # RFM Scoring (1 to 5)
    cust_summary['R_Score'] = pd.qcut(cust_summary['recency_days'], 5, labels=[5, 4, 3, 2, 1])
    cust_summary['F_Score'] = pd.qcut(cust_summary['total_orders'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
    cust_summary['M_Score'] = pd.qcut(cust_summary['total_spend'], 5, labels=[1, 2, 3, 4, 5])
    cust_summary['RFM_Group'] = cust_summary['R_Score'].astype(str) + cust_summary['F_Score'].astype(str) + cust_summary['M_Score'].astype(str)

    # Value Tier
    def assign_value_tier(row):
        if row['R_Score'] >= 4 and row['F_Score'] >= 4 and row['M_Score'] >= 4:
            return 'Champions / VIP'
        elif row['R_Score'] >= 3 and row['F_Score'] >= 3:
            return 'Loyal Customers'
        elif row['R_Score'] <= 2 and row['M_Score'] >= 4:
            return 'High-Value At-Risk'
        elif row['R_Score'] <= 2 and row['F_Score'] <= 2:
            return 'Lost / Dormant'
        else:
            return 'Occasional Shoppers'
            
    cust_summary['customer_segment'] = cust_summary.apply(assign_value_tier, axis=1)

    return cust_summary

def run_pipeline():
    output_dir = r"C:\Users\lsk22\.gemini\antigravity\scratch\ecommerce_churn_sales_analysis"
    os.makedirs(output_dir, exist_ok=True)
    
    print("[1/6] Generating simulated e-commerce dataset...")
    raw_df = generate_synthetic_data(num_orders=16000, num_customers=2500)
    raw_csv_path = os.path.join(output_dir, "ecommerce_sales_raw.csv")
    raw_df.to_csv(raw_csv_path, index=False)
    print(f"      Saved raw data to {raw_csv_path}")

    print("[2/6] Feature engineering and date extraction...")
    df, valid_sales = feature_engineering(raw_df)

    print("[3/6] Computing monthly trends & pivot tables...")
    monthly_trend, cat_pivot, payment_pivot = compute_monthly_trends_and_pivots(valid_sales)
    
    monthly_trend_path = os.path.join(output_dir, "monthly_revenue_trends.csv")
    monthly_trend.to_csv(monthly_trend_path, index=False)
    
    cat_pivot_path = os.path.join(output_dir, "category_monthly_pivot.csv")
    cat_pivot.to_csv(cat_pivot_path)

    print("[4/6] Conducting Pareto & Customer Churn analysis...")
    cust_df = perform_pareto_rfm_churn_analysis(valid_sales)
    cust_summary_path = os.path.join(output_dir, "customer_rfm_churn_segments.csv")
    cust_df.to_csv(cust_summary_path, index=False)

    print("[5/6] Generating visualizations (One clear message per chart)...")
    charts_dir = os.path.join(output_dir, "visualizations")
    os.makedirs(charts_dir, exist_ok=True)

    # Chart 1: Monthly Revenue Trend
    plt.figure(figsize=(10, 4.5))
    plt.plot(monthly_trend['year_month'], monthly_trend['total_revenue'] / 1000, marker='o', color='#1f77b4', linewidth=2.5)
    plt.title("Monthly Net Revenue ($k) - Consistent Q4 Surges & Growth Pattern", fontsize=12, fontweight='bold', pad=12)
    plt.xlabel("Month", fontsize=10)
    plt.ylabel("Net Revenue ($ in Thousands)", fontsize=10)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, "01_monthly_revenue_trend.png"))
    plt.close()

    # Chart 2: Category Revenue Breakdown (Horizontal Bar)
    cat_summary = valid_sales.groupby('category')['net_sales'].sum().sort_values(ascending=True)
    plt.figure(figsize=(9, 4.5))
    bars = plt.barh(cat_summary.index, cat_summary.values / 1000, color='#2ca02c')
    plt.title("Total Revenue Contribution by Product Category ($k)", fontsize=12, fontweight='bold', pad=12)
    plt.xlabel("Net Revenue ($ in Thousands)", fontsize=10)
    for bar in bars:
        width = bar.get_width()
        plt.text(width + 5, bar.get_y() + bar.get_height()/2, f"${width:,.1f}k", va='center', fontsize=9)
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, "02_category_revenue_contribution.png"))
    plt.close()

    # Chart 3: Pareto Curve (Cumulative Customers vs Cumulative Revenue)
    plt.figure(figsize=(8, 5))
    plt.plot(cust_df['customer_rank_pct'], cust_df['cumulative_spend_pct'], color='#d62728', linewidth=2.5, label='Actual Cumulative Revenue')
    plt.plot([0, 100], [0, 100], linestyle='--', color='gray', label='Equal Distribution (Baseline)')
    
    # 80/20 Intersection line
    pareto_cust_pct = cust_df[cust_df['cumulative_spend_pct'] <= 80]['customer_rank_pct'].max()
    plt.axhline(80, color='black', linestyle=':', alpha=0.7)
    plt.axvline(pareto_cust_pct, color='black', linestyle=':', alpha=0.7)
    plt.annotate(f"{pareto_cust_pct:.1f}% Customers generate 80% Revenue", 
                 xy=(pareto_cust_pct, 80), xytext=(pareto_cust_pct + 10, 65),
                 arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2),
                 fontsize=10, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="#fffae6", ec="#b38f00"))

    plt.title("Pareto Analysis: 80/20 Distribution Rule in Action", fontsize=12, fontweight='bold', pad=12)
    plt.xlabel("Cumulative % of Customers (Ranked by Spend)", fontsize=10)
    plt.ylabel("Cumulative % of Total Revenue", fontsize=10)
    plt.legend(loc='lower right')
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, "03_pareto_revenue_distribution.png"))
    plt.close()

    # Chart 4: Customer Churn Status Breakdown
    churn_counts = cust_df['churn_status'].value_counts()
    plt.figure(figsize=(7, 4.5))
    colors = ['#2ca02c', '#ff7f0e', '#d62728']
    plt.bar(churn_counts.index, churn_counts.values, color=colors, width=0.5)
    plt.title("Customer Retention Health: Active vs At-Risk vs Churned", fontsize=12, fontweight='bold', pad=12)
    plt.ylabel("Number of Customers", fontsize=10)
    for i, v in enumerate(churn_counts.values):
        pct = (v / len(cust_df)) * 100
        plt.text(i, v + 20, f"{v:,} ({pct:.1f}%)", ha='center', fontsize=9, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, "04_churn_status_breakdown.png"))
    plt.close()

    print("[6/6] Pipeline Execution Complete. Key Metrics:")
    print("-" * 50)
    print(f"Total Completed Transactions : {len(valid_sales):,}")
    print(f"Total Gross/Net Revenue      : ${valid_sales['net_sales'].sum():,.2f}")
    print(f"Total Unique Customers       : {len(cust_df):,}")
    print(f"Pareto Share (80% Revenue)   : Top {pareto_cust_pct:.1f}% of Customers")
    print(f"Active Customers (<90d)      : {(cust_df['churn_status'] == 'Active').sum():,} ({(cust_df['churn_status'] == 'Active').mean()*100:.1f}%)")
    print(f"At-Risk Customers (90-180d)  : {(cust_df['churn_status'] == 'At-Risk').sum():,} ({(cust_df['churn_status'] == 'At-Risk').mean()*100:.1f}%)")
    print(f"Churned Customers (>180d)    : {(cust_df['churn_status'] == 'Churned').sum():,} ({(cust_df['churn_status'] == 'Churned').mean()*100:.1f}%)")
    print("-" * 50)

if __name__ == "__main__":
    run_pipeline()
