import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Olist Customer Intelligence",
    page_icon="🛒",
    layout="wide"
)

# ── Load data ─────────────────────────────────────────────────────
@st.cache_data
def load_data():
    rfm    = pd.read_csv('data/rfm_segments.csv')
    churn  = pd.read_csv('data/churn_predictions_final.csv')
    master = pd.read_csv('data/master_clean.csv',
                         parse_dates=['order_purchase_timestamp'])
    return rfm, churn, master

rfm, churn, master = load_data()

# ── Colour map ────────────────────────────────────────────────────
SEG_COLORS = {
    'Champions':       '#534AB7',
    'Loyal Customers': '#0F6E56',
    'New Customers':   '#1D9E75',
    'Promising':       '#3B8BD4',
    'Needs Attention': '#EF9F27',
    'At Risk':         '#D85A30',
    'Cant Lose Them':  '#993C1D',
    'Lost':            '#888780'
}

# ── Header ────────────────────────────────────────────────────────
st.title("🛒 Olist E-commerce — Customer Intelligence Platform")
st.caption("End-to-end RFM segmentation + churn prediction on 93,000 Brazilian customers")
st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 1 — KPI cards
# ══════════════════════════════════════════════════════════════════
k1, k2, k3, k4, k5 = st.columns(5)

total_customers  = len(rfm)
champions        = len(rfm[rfm['segment'] == 'Champions'])
at_risk          = len(rfm[rfm['segment'] == 'At Risk'])
churn_rate       = churn['churned'].mean() * 100
avg_spend        = rfm['monetary'].mean()

k1.metric("Total Customers",    f"{total_customers:,}")
k2.metric("Champions",          f"{champions:,}",
          f"{champions/total_customers*100:.1f}% of base")
k3.metric("At Risk",            f"{at_risk:,}",
          f"{at_risk/total_customers*100:.1f}% of base", delta_color="inverse")
k4.metric("Churn Rate",         f"{churn_rate:.1f}%", delta_color="inverse")
k5.metric("Avg Customer Spend", f"BRL {avg_spend:.0f}")

st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 2 — RFM Segmentation
# ══════════════════════════════════════════════════════════════════
st.subheader("Customer Segmentation (RFM)")
col1, col2 = st.columns([1.6, 1])

with col1:
    seg_counts = rfm['segment'].value_counts().reset_index()
    seg_counts.columns = ['segment', 'count']
    seg_counts['color'] = seg_counts['segment'].map(SEG_COLORS)

    fig = px.bar(
        seg_counts.sort_values('count'),
        x='count', y='segment', orientation='h',
        color='segment', color_discrete_map=SEG_COLORS,
        text='count',
        labels={'count': 'Number of Customers', 'segment': ''},
        title='Customer count per segment'
    )
    fig.update_traces(texttemplate='%{text:,}', textposition='outside')
    fig.update_layout(showlegend=False, height=380,
                      margin=dict(l=0, r=40, t=40, b=0))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    seg_rev = rfm.groupby('segment')['monetary'].sum().reset_index()
    fig2 = px.pie(
        seg_rev, values='monetary', names='segment',
        color='segment', color_discrete_map=SEG_COLORS,
        title='Revenue share by segment',
        hole=0.35
    )
    fig2.update_layout(height=380, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 3 — RFM scatter + Avg spend
# ══════════════════════════════════════════════════════════════════
col3, col4 = st.columns([1.6, 1])

with col3:
    # Sample to keep chart fast
    sample = rfm.sample(min(5000, len(rfm)), random_state=42)
    fig3 = px.scatter(
        sample, x='recency', y='monetary',
        color='segment', color_discrete_map=SEG_COLORS,
        opacity=0.5, size_max=6,
        labels={'recency': 'Recency (days since last purchase)',
                'monetary': 'Total Spend (BRL)'},
        title='Recency vs Total Spend by segment'
    )
    fig3.update_layout(height=360, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    avg_m = rfm.groupby('segment')['monetary'].mean()\
               .reset_index().sort_values('monetary')
    fig4 = px.bar(
        avg_m, x='monetary', y='segment', orientation='h',
        color='segment', color_discrete_map=SEG_COLORS,
        labels={'monetary': 'Avg Spend (BRL)', 'segment': ''},
        title='Average spend per segment'
    )
    fig4.update_layout(showlegend=False, height=360,
                       margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 4 — Revenue over time
# ══════════════════════════════════════════════════════════════════
st.subheader("Revenue Trend Over Time")
master['month'] = master['order_purchase_timestamp'].dt.to_period('M').astype(str)
monthly = master.groupby('month')['total_payment'].sum().reset_index()
monthly.columns = ['month', 'revenue']
monthly = monthly[monthly['month'] >= '2017-01']  # remove sparse early data

fig5 = px.area(
    monthly, x='month', y='revenue',
    labels={'month': 'Month', 'revenue': 'Revenue (BRL)'},
    title='Monthly revenue — Olist platform',
    color_discrete_sequence=['#534AB7']
)
fig5.update_layout(height=300, margin=dict(l=0, r=0, t=40, b=0))
st.plotly_chart(fig5, use_container_width=True)

st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 5 — Churn predictions
# ══════════════════════════════════════════════════════════════════
st.subheader("Churn Prediction Model")

col5, col6 = st.columns(2)

with col5:
    churn_summary = churn['churned'].value_counts().reset_index()
    churn_summary.columns = ['status', 'count']
    churn_summary['status'] = churn_summary['status'].map(
        {1: 'Churned', 0: 'Retained'})
    fig6 = px.pie(
        churn_summary, values='count', names='status',
        color='status',
        color_discrete_map={'Churned': '#D85A30', 'Retained': '#0F6E56'},
        hole=0.4, title='Churn vs Retained (>90 day window)'
    )
    fig6.update_layout(height=320, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig6, use_container_width=True)

with col6:
    fig7 = px.histogram(
        churn, x='churn_probability', color='churned',
        color_discrete_map={1: '#D85A30', 0: '#0F6E56'},
        nbins=40, barmode='overlay', opacity=0.7,
        labels={'churn_probability': 'Predicted Churn Probability',
                'churned': 'Actual'},
        title='Predicted churn probability distribution'
    )
    fig7.update_layout(height=320, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig7, use_container_width=True)

st.divider()

# ══════════════════════════════════════════════════════════════════
# ROW 6 — Segment filter table
# ══════════════════════════════════════════════════════════════════
st.subheader("Explore Customers by Segment")

selected_seg = st.selectbox(
    "Select a segment to inspect:",
    options=['All'] + sorted(rfm['segment'].unique().tolist())
)

display_df = rfm if selected_seg == 'All' \
    else rfm[rfm['segment'] == selected_seg]

st.caption(f"Showing {len(display_df):,} customers")
st.dataframe(
    display_df[['customer_unique_id', 'recency', 'frequency',
                'monetary', 'rfm_score', 'segment']]
    .sort_values('monetary', ascending=False)
    .head(200),
    use_container_width=True, hide_index=True
)

# ── Footer ────────────────────────────────────────────────────────
st.divider()
st.caption("Built by Puja Jamankar · Olist Brazilian E-commerce Dataset · "
           "Tools: Python, Pandas, Scikit-learn, Streamlit, Plotly")
           