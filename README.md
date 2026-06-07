# 🛒 E-commerce Customer Intelligence Platform

> End-to-end data analytics project on 100,000+ real Brazilian e-commerce orders — featuring RFM customer segmentation, churn prediction modelling, and an interactive business dashboard.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.x-F7931E?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-0F6E56?style=flat-square)

---

## 📌 Business Problem

Olist, Brazil's largest e-commerce marketplace, struggles with a critical retention problem: **93% of customers never return after their first purchase.** This project builds a complete customer intelligence system to:

- Identify which customers are Champions, At-Risk, or Lost
- Quantify the revenue at stake from churning customers
- Predict whether a new customer will churn — based only on their first-order experience
- Deliver actionable insights through a live interactive dashboard

---

## 📊 Key Findings

| Insight | Number |
|---|---|
| Total customers analysed | 93,349 |
| Customers who bought only once | ~93% |
| At-Risk customers identified | 13,164 |
| Estimated revenue at risk | BRL 3.9M+ |
| Champion customers (top tier) | 6,492 |
| Churn model AUC (leakage-free) | 0.581 |

> **Top insight:** A customer's first-order experience (price, delivery delay, review score) has weak predictive power for return purchases. Olist's churn problem is structural — driven by marketplace discovery patterns, not service quality. The business fix is loyalty programs and post-purchase email re-engagement, not operational improvements alone.

---

## 🗂 Project Structure

```
├── data/
│   ├── master_clean.csv          # Cleaned & merged master table (110k rows)
│   ├── rfm_segments.csv          # RFM scores + segment labels per customer
│   └── churn_predictions_final.csv  # Churn probability per customer
├── outputs/
│   ├── rfm_analysis.png          # RFM segmentation charts
│   └── churn_final.png           # Churn model results
├── explore.py                    # Phase 1 — data loading & health check
├── cleaning.py                   # Phase 2 — cleaning, merging, feature creation
├── rfm.py                        # Phase 3 — RFM scoring & segmentation
├── churn.py                      # Phase 4 — churn prediction model
├── dashboard.py                  # Phase 5 — Streamlit interactive dashboard
└── README.md
```

---

## ⚙️ Pipeline Overview

```
Raw CSVs (9 tables)
      ↓
  Data Cleaning
  • Fix date dtypes
  • Filter delivered orders only
  • Merge all 9 tables into master_clean.csv
  • Engineer delivery_delay, is_late, order_month
      ↓
  RFM Segmentation
  • Score each customer 1–5 on Recency, Frequency, Monetary
  • Label into 7 business segments
  • Visualise segment distribution + revenue share
      ↓
  Churn Prediction
  • Define churn: 1 order, account >90 days old
  • Features: first-order economics + delivery experience + location
  • Balance with SMOTE (96.5% → 50/50 training set)
  • Train Logistic Regression, Random Forest, Gradient Boosting
  • Best model: Gradient Boosting (AUC 0.581)
      ↓
  Streamlit Dashboard
  • 5 live KPI cards
  • Interactive segment explorer
  • Monthly revenue trend
  • Churn probability distribution
```

---

## � What's Included vs. What You Need

| Component | Status | Notes |
|---|---|---|
| Python scripts (explore, cleaning, rfm, churn) | ✅ Included | Code to reproduce entire pipeline |
| Dashboard script | ✅ Included | `streamlit run dashboard.py` |
| Processed data (master_clean.csv, rfm_segments.csv, churn_predictions_final.csv) | ✅ Included | Ready for dashboard |
| **Raw Olist CSVs** (customers, orders, order_items, etc.) | ❌ Not included | Download from [Kaggle dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| requirements.txt | ✅ Included | `pip install -r requirements.txt` |

**TL;DR:** Clone and run `streamlit run dashboard.py` immediately. To reproduce the analysis from scratch, download the raw Kaggle dataset.

---

## �🔬 Modelling Decisions & Lessons Learned

This project involved three iterations of the churn model, each teaching a real-world lesson:

**Iteration 1 — AUC 1.0 (data leakage)**
Features included `recency` and `frequency`, which are mathematically derived from the same definition as the churn label. The model was reading the answer from the question paper. Discarded.

**Iteration 2 — AUC 0.995 (leakage via aggregation)**
Aggregate features like `days_active` (last order − first order) and `unique_categories` silently encoded total order count — again leaking into the label. Discarded.

**Iteration 3 — AUC 0.581 (truly leakage-free)**
Features restricted strictly to information available at the moment of a customer's first purchase: price, freight, payment method, review score, delivery delay, order timing, and state. This is the honest, deployable model. A realistic AUC for this problem — and an important business signal in itself.

> "An AUC of 0.58 tells you more than an AUC of 0.99 when you understand why."

---

## 📈 RFM Segmentation Results

| Segment | Customers | Avg Recency | Avg Spend (BRL) | Business Action |
|---|---|---|---|---|
| Needs Attention | 35,168 | 277 days | 122 | Re-engagement emails |
| New Customers | 14,980 | 91 days | 163 | Onboarding campaign |
| Loyal Customers | 14,207 | 153 days | 207 | Loyalty rewards |
| At Risk | 13,164 | 394 days | 244 | Win-back offers |
| Champions | 6,492 | 91 days | 312 | VIP treatment |
| Lost | 6,316 | 397 days | 56 | Last-chance discount |
| Promising | 3,022 | 220 days | 54 | Upsell campaigns |

---

## 🚀 How to Run Locally

### Quick Start — Dashboard Only (No Raw Data Needed)
```bash
# 1. Clone the repo
git clone https://github.com/jamankarpuja/E-commerce-Customer-Intelligence-Platform.git
cd E-commerce-Customer-Intelligence-Platform

# 2. Create virtual environment
python -m venv venv
.\venv\Scripts\activate      # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the dashboard
streamlit run dashboard.py
```
The dashboard displays pre-computed RFM segments and churn predictions from `data/` folder. **No raw data download needed.**

---

### Full Reproduction — Run the Entire Pipeline
To reproduce from raw Olist data:

```bash
# 1-3. Same as above ↑

# 4. Download raw Olist dataset
# Go to: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
# Download and extract all 9 CSVs into the data/ folder:
#   - olist_customers_dataset.csv
#   - olist_orders_dataset.csv
#   - olist_order_items_dataset.csv
#   - olist_order_payments_dataset.csv
#   - olist_order_reviews_dataset.csv
#   - olist_products_dataset.csv
#   - olist_sellers_dataset.csv
#   - olist_geolocation_dataset.csv
#   - product_category_name_translation.csv

# 5. Run the pipeline in order
python explore.py        # Data loading & health check
python cleaning.py       # Cleaning, merging 9 tables → master_clean.csv
python rfm.py           # RFM scoring & segmentation
python churn.py         # Churn prediction model training

# 6. Launch the dashboard
streamlit run dashboard.py
```

---

## 🛠 Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.12 | Core language |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Static visualisations |
| Scikit-learn | ML models + evaluation |
| imbalanced-learn | SMOTE oversampling |
| Plotly | Interactive charts |
| Streamlit | Live dashboard |

---

## 📁 Dataset

**Brazilian E-Commerce Public Dataset by Olist**
- Source: [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- 9 relational tables, 100k orders, 2016–2018
- Freely available under CC BY-NC-SA 4.0 license

---

## 👤 Author

**Puja Jamankar** — Data Analyst | 2026 Graduate

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=flat-square)](https://linkedin.com/in/YOUR_PROFILE)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat-square)](https://github.com/YOUR_USERNAME)

---

*Built as part of a portfolio project to demonstrate end-to-end data analytics capability — from raw CSV to business dashboard.*
