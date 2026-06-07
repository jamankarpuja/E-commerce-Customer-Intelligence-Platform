import pandas as pd

# Load all tables
orders = pd.read_csv('data/olist_orders_dataset.csv')
items = pd.read_csv('data/olist_order_items_dataset.csv')
customers = pd.read_csv('data/olist_customers_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')
reviews = pd.read_csv('data/olist_order_reviews_dataset.csv')
payments = pd.read_csv('data/olist_order_payments_dataset.csv')

# Quick health check
for name, df in [('orders', orders), ('items', items), ('customers', customers)]:
    print(f"\n--- {name} ---")
    print(f"Shape: {df.shape}")
    print(f"Nulls:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
    print(df.dtypes)
