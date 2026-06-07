import pandas as pd
import numpy as np

# ── Load all tables ──────────────────────────────────────────────
orders    = pd.read_csv('data/olist_orders_dataset.csv')
items     = pd.read_csv('data/olist_order_items_dataset.csv')
customers = pd.read_csv('data/olist_customers_dataset.csv')
products  = pd.read_csv('data/olist_products_dataset.csv')
reviews   = pd.read_csv('data/olist_order_reviews_dataset.csv')
payments  = pd.read_csv('data/olist_order_payments_dataset.csv')

# ── Fix 1: Convert all date columns from string → datetime ───────
date_cols = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

print("✅ Dates converted. Sample:")
print(orders[date_cols].dtypes)

# ── Fix 2: Keep only DELIVERED orders (for RFM analysis) ─────────
orders_delivered = orders[orders['order_status'] == 'delivered'].copy()
print(f"\n✅ Delivered orders: {len(orders_delivered):,} out of {len(orders):,}")
print(f"   Dropped: {len(orders) - len(orders_delivered):,} non-delivered rows")

# ── Fix 3: Merge into one master table ───────────────────────────
# orders + items
df = orders_delivered.merge(items, on='order_id', how='left')

# + customers
df = df.merge(customers, on='customer_id', how='left')

# + payments (sum payment per order first, since one order can have split payments)
payments_agg = payments.groupby('order_id').agg(
    total_payment=('payment_value', 'sum'),
    payment_installments=('payment_installments', 'max'),
    payment_type=('payment_type', 'first')
).reset_index()
df = df.merge(payments_agg, on='order_id', how='left')

# + reviews (take latest review per order)
reviews_clean = reviews.sort_values('review_creation_date').drop_duplicates('order_id', keep='last')
df = df.merge(reviews_clean[['order_id', 'review_score']], on='order_id', how='left')

print(f"\n✅ Master table shape: {df.shape}")
print(f"   Columns: {list(df.columns)}")

# ── Fix 4: Create useful derived columns ─────────────────────────
# Delivery delay (in days)
df['delivery_delay_days'] = (
    df['order_delivered_customer_date'] - df['order_estimated_delivery_date']
).dt.days

# Was delivery late?
df['is_late'] = df['delivery_delay_days'] > 0

# Order month and year (for time-series analysis later)
df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M')
df['order_year']  = df['order_purchase_timestamp'].dt.year

print("\n✅ Derived columns added: delivery_delay_days, is_late, order_month, order_year")

# ── Final null check ─────────────────────────────────────────────
print("\n── Null check on master table ──")
nulls = df.isnull().sum()
print(nulls[nulls > 0])

# ── Save the clean master table ──────────────────────────────────
df.to_csv('data/master_clean.csv', index=False)
print("\n✅ Saved: data/master_clean.csv")
print(f"   Final shape: {df.shape[0]:,} rows × {df.shape[1]} columns")