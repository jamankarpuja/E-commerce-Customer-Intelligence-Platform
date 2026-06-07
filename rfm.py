import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ── Load master table ────────────────────────────────────────────
df = pd.read_csv('data/master_clean.csv', parse_dates=['order_purchase_timestamp'])

# Drop the tiny nulls that remain
df = df.dropna(subset=['order_delivered_customer_date', 'total_payment'])

print(f"Working with {len(df):,} rows after dropping tiny nulls")

# ── Step 1: Collapse to one row per customer per order ───────────
# (Currently one row per item — we need one row per order for RFM)
orders_per_customer = df.groupby(['customer_unique_id', 'order_id']).agg(
    order_date=('order_purchase_timestamp', 'max'),
    order_value=('total_payment', 'max')   # payment is already per order
).reset_index()

print(f"Unique customers: {orders_per_customer['customer_unique_id'].nunique():,}")
print(f"Unique orders:    {orders_per_customer['order_id'].nunique():,}")

# ── Step 2: Calculate R, F, M ────────────────────────────────────
# Reference date = day after the last order in dataset (simulate "today")
reference_date = orders_per_customer['order_date'].max() + pd.Timedelta(days=1)
print(f"\nReference date (simulated today): {reference_date.date()}")

rfm = orders_per_customer.groupby('customer_unique_id').agg(
    recency=('order_date',   lambda x: (reference_date - x.max()).days),
    frequency=('order_id',   'count'),
    monetary=('order_value', 'sum')
).reset_index()

rfm['monetary'] = rfm['monetary'].round(2)

print(f"\nRFM table shape: {rfm.shape}")
print("\nRFM Summary stats:")
print(rfm[['recency', 'frequency', 'monetary']].describe().round(2))

# ── Step 3: Score each customer 1–5 on R, F, M ──────────────────
# Recency: lower days = better = score 5
rfm['r_score'] = pd.qcut(rfm['recency'],   q=5, labels=[5,4,3,2,1]).astype(int)
# Frequency and Monetary: higher = better = score 5
rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), q=5, labels=[1,2,3,4,5]).astype(int)
rfm['m_score'] = pd.qcut(rfm['monetary'],  q=5, labels=[1,2,3,4,5]).astype(int)

# Combined RFM score (max 15)
rfm['rfm_score'] = rfm['r_score'] + rfm['f_score'] + rfm['m_score']

print("\nRFM score distribution:")
print(rfm['rfm_score'].value_counts().sort_index())

# ── Step 4: Label customer segments ─────────────────────────────
def assign_segment(row):
    r, f, m = row['r_score'], row['f_score'], row['m_score']
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    elif r >= 3 and f >= 3 and m >= 3:
        return 'Loyal Customers'
    elif r >= 4 and f <= 2:
        return 'New Customers'
    elif r >= 3 and f <= 2 and m <= 2:
        return 'Promising'
    elif r <= 2 and f >= 3 and m >= 3:
        return 'At Risk'
    elif r == 1 and f >= 4 and m >= 4:
        return 'Cant Lose Them'
    elif r <= 2 and f <= 2 and m <= 2:
        return 'Lost'
    else:
        return 'Needs Attention'

rfm['segment'] = rfm.apply(assign_segment, axis=1)

print("\n── Segment breakdown ──")
seg_summary = rfm.groupby('segment').agg(
    customer_count=('customer_unique_id', 'count'),
    avg_recency=('recency', 'mean'),
    avg_frequency=('frequency', 'mean'),
    avg_monetary=('monetary', 'mean')
).round(2).sort_values('customer_count', ascending=False)
print(seg_summary)

# ── Step 5: Visualize ────────────────────────────────────────────
segment_colors = {
    'Champions':       '#534AB7',
    'Loyal Customers': '#0F6E56',
    'New Customers':   '#1D9E75',
    'Promising':       '#3B8BD4',
    'Needs Attention': '#EF9F27',
    'At Risk':         '#D85A30',
    'Cant Lose Them':  '#993C1D',
    'Lost':            '#888780'
}

fig = plt.figure(figsize=(16, 10))
fig.suptitle('Olist E-commerce — RFM Customer Segmentation', fontsize=16, fontweight='bold', y=0.98)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

# Plot 1: Segment size (bar chart)
ax1 = fig.add_subplot(gs[0, :2])
seg_counts = rfm['segment'].value_counts()
colors_list = [segment_colors.get(s, '#888780') for s in seg_counts.index]
bars = ax1.barh(seg_counts.index, seg_counts.values, color=colors_list, height=0.6)
ax1.set_xlabel('Number of Customers')
ax1.set_title('Customer count per segment', fontweight='bold')
for bar, val in zip(bars, seg_counts.values):
    ax1.text(bar.get_width() + 30, bar.get_y() + bar.get_height()/2,
             f'{val:,}', va='center', fontsize=10)
ax1.set_xlim(0, seg_counts.max() * 1.18)
ax1.spines[['top','right']].set_visible(False)

# Plot 2: Segment revenue share (pie)
ax2 = fig.add_subplot(gs[0, 2])
seg_revenue = rfm.groupby('segment')['monetary'].sum().sort_values(ascending=False)
top5 = seg_revenue.head(5)
others = seg_revenue.iloc[5:].sum()
if others > 0:
    top5['Others'] = others
pie_colors = [segment_colors.get(s, '#888780') for s in top5.index]
ax2.pie(top5.values, labels=top5.index, autopct='%1.1f%%',
        colors=pie_colors, startangle=140, textprops={'fontsize': 8})
ax2.set_title('Revenue share by segment', fontweight='bold')

# Plot 3: Avg Recency vs Monetary scatter
ax3 = fig.add_subplot(gs[1, :2])
for seg in rfm['segment'].unique():
    subset = rfm[rfm['segment'] == seg]
    ax3.scatter(subset['recency'], subset['monetary'],
                label=seg, alpha=0.4, s=15,
                color=segment_colors.get(seg, '#888780'))
ax3.set_xlabel('Recency (days since last purchase)')
ax3.set_ylabel('Total Spend (BRL)')
ax3.set_title('Recency vs Monetary value by segment', fontweight='bold')
ax3.legend(fontsize=7, loc='upper right')
ax3.spines[['top','right']].set_visible(False)

# Plot 4: Avg monetary per segment
ax4 = fig.add_subplot(gs[1, 2])
seg_avg_monetary = rfm.groupby('segment')['monetary'].mean().sort_values()
bar_colors = [segment_colors.get(s, '#888780') for s in seg_avg_monetary.index]
ax4.barh(seg_avg_monetary.index, seg_avg_monetary.values, color=bar_colors, height=0.6)
ax4.set_xlabel('Avg Spend (BRL)')
ax4.set_title('Avg spend per segment', fontweight='bold')
ax4.spines[['top','right']].set_visible(False)

plt.savefig('outputs/rfm_analysis.png', dpi=150, bbox_inches='tight')
print("\n✅ Chart saved: outputs/rfm_analysis.png")

# ── Save RFM table ───────────────────────────────────────────────
rfm.to_csv('data/rfm_segments.csv', index=False)
print("✅ Saved: data/rfm_segments.csv")
print("\n── Done! Your RFM segmentation is complete ──")