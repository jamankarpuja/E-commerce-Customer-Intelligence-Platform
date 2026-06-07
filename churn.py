import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (classification_report, roc_auc_score,
                             roc_curve, confusion_matrix, ConfusionMatrixDisplay)
from sklearn.preprocessing import StandardScaler
try:
    from imblearn.over_sampling import SMOTE
    SMOTE_AVAILABLE = True
except ImportError:
    SMOTE_AVAILABLE = False
import warnings
warnings.filterwarnings('ignore')

# ── Load ─────────────────────────────────────────────────────────
df = pd.read_csv('data/master_clean.csv', parse_dates=['order_purchase_timestamp'])
df['is_late']             = df['is_late'].fillna(False).astype(int)
df['review_score']        = df['review_score'].fillna(df['review_score'].median())
df['delivery_delay_days'] = df['delivery_delay_days'].fillna(0)

print("Building truly leakage-free churn model...")
print("Strategy: features from FIRST ORDER ONLY → predict if they return")

reference_date = pd.Timestamp('2018-08-29')

# ── Step 1: Keep only each customer's FIRST order row ────────────
first_orders = (df.sort_values('order_purchase_timestamp')
                  .groupby('customer_unique_id')
                  .first()
                  .reset_index())

# ── Step 2: Total orders (used only for label, not as feature) ───
order_counts = (df.groupby('customer_unique_id')['order_id']
                  .nunique()
                  .reset_index()
                  .rename(columns={'order_id': 'total_orders'}))

first_orders = first_orders.merge(order_counts, on='customer_unique_id')

# ── Step 3: Time features ────────────────────────────────────────
first_orders['days_since_first'] = (
    reference_date - first_orders['order_purchase_timestamp']).dt.days
first_orders['order_month']  = first_orders['order_purchase_timestamp'].dt.month
first_orders['order_dow']    = first_orders['order_purchase_timestamp'].dt.dayofweek

# ── Step 4: Label — churn within 90 days of first purchase ───────
# Churned = first order >90 days ago AND never came back
first_orders['churned'] = (
    (first_orders['days_since_first'] > 90) &
    (first_orders['total_orders'] == 1)
).astype(int)

# Only include customers old enough to be labeled
model_df = first_orders[first_orders['days_since_first'] > 90].copy()

# ── Step 5: Features — ONLY from first order ────────────────────
# Nothing that encodes how many orders they made
model_df['used_installments'] = (model_df['payment_installments'] > 1).astype(int)

# State encoding
top_states = model_df['customer_state'].value_counts().head(5).index.tolist()
model_df['state_grp'] = model_df['customer_state'].apply(
    lambda x: x if x in top_states else 'Other')
state_dummies = pd.get_dummies(model_df['state_grp'], prefix='st', drop_first=True)
model_df = pd.concat([model_df, state_dummies], axis=1)

feature_cols = [
    # First order economics
    'price',
    'freight_value',
    'total_payment',
    'used_installments',
    # First order experience
    'review_score',
    'is_late',
    'delivery_delay_days',
    # Time context
    'order_month',
    'order_dow',
] + [c for c in model_df.columns if c.startswith('st_')]

model_df = model_df.dropna(subset=feature_cols + ['churned'])
X = model_df[feature_cols].astype(float)
y = model_df['churned']

print(f"\nCustomers: {len(model_df):,}")
print(f"Churned:   {y.sum():,} ({y.mean()*100:.1f}%)")
print(f"Retained:  {(y==0).sum():,} ({(1-y.mean())*100:.1f}%)")
print(f"Features:  {feature_cols}")

# ── Step 6: Split ────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# ── Step 7: SMOTE on training set only ──────────────────────────
if SMOTE_AVAILABLE:
    sm = SMOTE(random_state=42, k_neighbors=5)
    X_train_bal, y_train_bal = sm.fit_resample(X_train, y_train)
    print(f"\nAfter SMOTE — Churned: {y_train_bal.sum():,} | "
          f"Retained: {(y_train_bal==0).sum():,}")
else:
    X_train_bal, y_train_bal = X_train, y_train

scaler   = StandardScaler()
Xtr_sc   = scaler.fit_transform(X_train_bal)
Xte_sc   = scaler.transform(X_test)

# ── Step 8: Train models ─────────────────────────────────────────
models = {
    'Logistic Regression': (
        LogisticRegression(max_iter=1000, random_state=42), True),
    'Random Forest': (
        RandomForestClassifier(n_estimators=300, max_depth=8,
                               random_state=42, n_jobs=-1), False),
    'Gradient Boosting': (
        GradientBoostingClassifier(n_estimators=300, learning_rate=0.05,
                                   max_depth=4, random_state=42), False),
}

results = {}
print("\n── Model Comparison ──")
for name, (model, scaled) in models.items():
    Xtr = Xtr_sc if scaled else X_train_bal
    Xte = Xte_sc if scaled else X_test
    model.fit(Xtr, y_train_bal)
    y_pred = model.predict(Xte)
    y_prob = model.predict_proba(Xte)[:, 1]
    auc    = roc_auc_score(y_test, y_prob)
    rep    = classification_report(y_test, y_pred, output_dict=True)
    results[name] = dict(model=model, auc=auc, prob=y_prob, pred=y_pred, report=rep)
    print(f"\n{name}")
    print(f"  AUC-ROC:   {auc:.4f}")
    print(f"  Precision: {rep['1']['precision']:.4f}")
    print(f"  Recall:    {rep['1']['recall']:.4f}")
    print(f"  F1-score:  {rep['1']['f1-score']:.4f}")

best_name = max(results, key=lambda k: results[k]['auc'])
best = results[best_name]
print(f"\n✅ Best model: {best_name} (AUC = {best['auc']:.4f})")

# ── Feature importance ────────────────────────────────────────────
rf = results['Random Forest']['model']
feat_imp = pd.DataFrame({'feature': feature_cols,
                         'importance': rf.feature_importances_})\
             .sort_values('importance', ascending=False)
print("\n── Feature Importances ──")
print(feat_imp.to_string(index=False))

# ── Plots ─────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Churn Prediction — Truly Leakage-Free Model (First Order Features Only)',
             fontsize=13, fontweight='bold')

ax = axes[0]
for (name, res), color in zip(results.items(), ['#534AB7','#0F6E56','#D85A30']):
    fpr, tpr, _ = roc_curve(y_test, res['prob'])
    ax.plot(fpr, tpr, label=f"{name} (AUC={res['auc']:.3f})", lw=2, color=color)
ax.plot([0,1],[0,1],'--', color='#888780', lw=1)
ax.set_xlabel('False Positive Rate'); ax.set_ylabel('True Positive Rate')
ax.set_title('ROC Curve — all models'); ax.legend(fontsize=8)
ax.spines[['top','right']].set_visible(False)

ax = axes[1]
cm = confusion_matrix(y_test, best['pred'])
ConfusionMatrixDisplay(cm, display_labels=['Retained','Churned'])\
    .plot(ax=ax, colorbar=False, cmap='Blues')
ax.set_title(f'Confusion Matrix — {best_name}')

ax = axes[2]
top = feat_imp.head(9)
colors = ['#534AB7' if i < 3 else '#9F9BDB' for i in range(len(top))]
ax.barh(top['feature'][::-1], top['importance'][::-1],
        color=colors[::-1], height=0.6)
ax.set_xlabel('Importance'); ax.set_title('Feature importances (first order only)')
ax.spines[['top','right']].set_visible(False)

plt.tight_layout()
plt.savefig('outputs/churn_final.png', dpi=150, bbox_inches='tight')
print("\n✅ Saved: outputs/churn_final.png")

# ── Save predictions ──────────────────────────────────────────────
model_df['churn_probability'] = rf.predict_proba(
    model_df[feature_cols].astype(float))[:, 1]
model_df['churn_prediction']  = rf.predict(
    model_df[feature_cols].astype(float))
model_df[['customer_unique_id','churned','churn_probability','churn_prediction']]\
    .to_csv('data/churn_predictions_final.csv', index=False)
print("✅ Saved: data/churn_predictions_final.csv")
print("\n── Phase 4 truly complete ──")