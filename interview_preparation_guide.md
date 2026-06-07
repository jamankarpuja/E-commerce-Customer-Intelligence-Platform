# 🎯 Interview Preparation Guide
## E-commerce Customer Intelligence Platform
### Everything you need to ace your data analyst interview

---

> **How to use this file:**
> Read it once fully. Then read it again 1 day before your interview.
> Don't memorise word-for-word — understand the logic, then say it in your own words.

---

# PART 1 — YOUR PROJECT IN PLAIN ENGLISH
## "What did you build?" — Say this in under 60 seconds

> *"I built a customer intelligence platform on real e-commerce data from Olist —
> Brazil's largest marketplace. The dataset had 100,000 orders across 93,000 customers.
> I found that 93% of customers never came back after their first purchase.
> So I did two things: first, I segmented all customers using RFM analysis to find
> who is loyal, who is at risk, and who is lost. Second, I built a machine learning
> model to predict whether a new customer will churn. The whole thing ended with
> a live interactive dashboard that a business team could actually use."*

That's your elevator pitch. Memorise the structure, not the words.

---

# PART 2 — YOUR PROJECT TIMELINE
## What you did, step by step, and WHY

---

## PHASE 1 — Setup & Data Loading

### What you did:
- Downloaded the Olist dataset from Kaggle (9 CSV files)
- Loaded all tables into Python using Pandas
- Ran a health check: shape, nulls, data types

### What you found:
- Orders table: 99,441 rows, 8 columns
- 3 columns had nulls (order_approved_at, delivery dates) — but these were EXPECTED nulls
- All date columns were stored as STRING (object), not datetime — this needed fixing
- Items table had 112,650 rows vs 99,441 orders — meaning some orders had multiple products

### Why this matters in an interview:
> *"Before writing any code, I always do a health check. Nulls and wrong data types
> are the two most common issues in real company data. I found both here immediately."*

---

## PHASE 2 — Data Cleaning

### What you did:
- Converted all 5 date columns from string → datetime using `pd.to_datetime()`
- Filtered to only DELIVERED orders (removed 2,963 non-delivered rows)
- Merged all 9 tables into one master table
- Aggregated payments per order (one order can have split payments)
- Created new columns: delivery_delay_days, is_late, order_month, order_year

### Why you filtered only delivered orders:
> *"For RFM analysis, I only want completed transactions. A cancelled or pending
> order doesn't represent real customer behaviour — including them would distort
> my recency and monetary calculations."*

### Final output:
- master_clean.csv: 110,197 rows × 26 columns
- More rows than orders because multi-item orders expand to one row per item

### Key interview question: "Why does your master table have MORE rows than orders?"
> *"Because I joined the orders table with the items table. One order can have
> 3 products — so it becomes 3 rows in the joined table. This is a standard
> one-to-many join result. I handled this later by aggregating back to
> one row per customer when needed."*

---

## PHASE 3 — RFM Segmentation

### What is RFM? (Explain this simply)

RFM stands for:

| Letter | Full Word | Question it answers | How measured |
|--------|-----------|--------------------|--------------------|
| R | Recency | How recently did they buy? | Days since last order |
| F | Frequency | How often do they buy? | Total number of orders |
| M | Monetary | How much do they spend? | Total money spent |

### Why RFM?
> *"RFM is one of the most widely used frameworks in marketing analytics.
> It's simple, explainable, and directly actionable. Every e-commerce company
> uses some version of it. I chose it because it produces segments that
> a marketing team can immediately act on — unlike clustering algorithms
> that produce segments labelled 'Cluster 0', 'Cluster 1' which nobody knows
> what to do with."*

### How scoring works:
- Each customer gets a score of 1 to 5 on each of R, F, M
- Score 5 = best (most recent, most frequent, highest spender)
- Score 1 = worst
- Combined RFM score = R + F + M (ranges from 3 to 15)

### Your 7 segments and what they mean:

| Segment | Count | Business meaning | What to do |
|---------|-------|-----------------|------------|
| Needs Attention | 35,168 | Mid-range, going cold | Send re-engagement emails |
| New Customers | 14,980 | Bought recently, only once | Onboarding campaign, first loyalty point |
| Loyal Customers | 14,207 | Buy regularly, decent spend | Reward them, ask for referrals |
| At Risk | 13,164 | Used to buy, now quiet | Win-back offer, personal email |
| Champions | 6,492 | Best customers — recent, frequent, high spend | VIP treatment, early access to sales |
| Lost | 6,316 | Long gone, low spend | Last-chance deep discount |
| Promising | 3,022 | Recent but very low spend | Upsell, show premium products |

### The most important business insight from RFM:
> *"I found that At Risk customers (13,164 people) had an average spend of BRL 244.
> If even 10% of them could be retained, that's 1,316 customers × BRL 244 =
> BRL 321,000 in recovered revenue. That's a number I can present to a business team."*

### Cross-question: "Why not use K-Means clustering instead of RFM?"
> *"K-Means is unsupervised — it groups customers by mathematical similarity
> but the segments have no inherent business meaning. You get 'Cluster 2' and
> you don't know what to do with it. RFM segments are directly interpretable —
> 'At Risk' tells a marketing manager exactly what action to take.
> For a first project, explainability beats complexity."*

### Cross-question: "Why did you score 1-5 and not 1-10?"
> *"A 5-point scale is standard in RFM literature and gives enough granularity
> without over-segmenting. With 93,000 customers split into 5 buckets per dimension,
> each bucket has roughly 18,000 customers — statistically meaningful.
> A 10-point scale would create buckets of 9,000 which is fine too,
> but 5 is the industry convention."*

---

## PHASE 4 — Churn Prediction Model

### What is churn?
Churn means a customer stopped buying from you.

### How you defined churn (and why):
> *"I defined a customer as churned if they made only 1 purchase AND their
> first purchase was more than 90 days ago. The 90-day window is important —
> you can't label someone as churned if they bought yesterday.
> They might just be thinking about their next purchase."*

### The three model iterations — THIS IS YOUR STRONGEST INTERVIEW STORY

---

#### ❌ Iteration 1 — AUC 1.0 (Data Leakage — caught and fixed)

**What happened:**
First model got perfect AUC of 1.0 — every prediction was correct.

**Why this is bad:**
A perfect score in real data means something is wrong.

**What was the problem:**
Features included `recency` (days since last purchase) and `frequency` (number of orders). But churn is defined as "bought only once" — so frequency IS the churn label. The model wasn't learning — it was just reading the answer directly.

**What is data leakage:**
> *"Data leakage is when information that wouldn't be available at prediction time
> accidentally gets included as a feature during training. It's like giving students
> the answer sheet during an exam — they score 100% but learn nothing."*

**How you caught it:**
> *"I noticed the AUC was exactly 1.0000 — not 0.99, not 0.998, exactly 1.0.
> That's statistically impossible with real messy data. I immediately looked at
> my feature importances and saw recency at 0.42 and days_since_first at 0.28 —
> both directly derived from order dates, which define churn itself."*

---

#### ❌ Iteration 2 — AUC 0.995 (Still leakage — caught again)

**What happened:**
Removed obvious leaky features, added richer aggregate features.
AUC was 0.995 — still suspiciously high.

**What was the problem:**
New features like `days_active` (last order date − first order date) and `unique_categories` (total products bought) both implicitly encode total order count. A customer who bought once has days_active = 0 always. The model found this shortcut.

**The lesson:**
> *"Leakage doesn't always look obvious. Any feature that aggregates ACROSS ALL
> orders for a customer can encode whether they had multiple orders — which is
> exactly what we're trying to predict. I had to step back and ask:
> 'Would I have this information before the customer decided to churn or return?'
> The answer was no."*

---

#### ✅ Iteration 3 — AUC 0.581 (Truly leakage-free — final model)

**What changed:**
Restricted ALL features to only what is known from the customer's FIRST ORDER:
- Price paid
- Freight/shipping cost
- Payment method (installments or not)
- Review score they gave
- Was the delivery late?
- How many days late?
- Which month and day they ordered
- Which state they are in

**The result: AUC 0.581**

**Is 0.581 good or bad?**
> *"0.581 is honest. It tells a real story: a customer's first order experience
> is a WEAK predictor of whether they will return. That means Olist's
> churn problem is structural — most customers find Olist through a Google
> search for a specific product, buy it once, and never think of Olist again.
> No machine learning model can fix that. The business fix is loyalty programs,
> post-purchase emails, and building brand awareness — not improving delivery times."*

**What is AUC-ROC?**
> *"AUC stands for Area Under the ROC Curve. It measures how well the model
> separates churned from retained customers. 0.5 = random guessing (coin flip).
> 1.0 = perfect. 0.6–0.7 is acceptable for a difficult real-world problem.
> 0.8+ is good. 0.9+ is suspicious unless the problem is very simple."*

---

### The class imbalance problem and SMOTE

**Problem found:**
96.5% of customers in the dataset were churned. Only 3.5% retained.

**Why this breaks models:**
> *"A model that predicts 'churned' for EVERYONE gets 96.5% accuracy.
> But it's completely useless — it never identifies a retained customer.
> This is the class imbalance problem. Accuracy becomes a misleading metric."*

**Solution — SMOTE:**
> *"SMOTE stands for Synthetic Minority Oversampling Technique.
> Instead of just duplicating retained customers (which causes overfitting),
> SMOTE creates NEW synthetic retained customer samples by interpolating
> between existing ones. This balanced the training set to 50/50
> without touching the test set — so evaluation stayed honest."*

**Important:** SMOTE is only applied to TRAINING data, never to test data.
> *"If I applied SMOTE to test data too, I'd be evaluating on fake data.
> The test set must always represent real-world distribution."*

---

### Feature importances — what actually predicts churn

| Rank | Feature | Importance | What it means |
|------|---------|------------|--------------|
| 1 | used_installments | 0.271 | Paying in installments signals financial planning — these customers may be more deliberate buyers |
| 2 | st_Other (non-top-5 states) | 0.163 | Smaller cities / states have different return patterns |
| 3 | st_RJ (Rio de Janeiro) | 0.126 | Location matters — urban vs rural customer behaviour differs |
| 4 | st_SP (São Paulo) | 0.126 | São Paulo is Brazil's biggest market — different dynamics |
| 5 | order_dow (day of week) | 0.098 | Customers who order on weekdays vs weekends behave differently |

### Cross-question: "Why is review_score not the top predictor?"
> *"Intuitively you'd expect a bad review = high churn. But the data shows
> review score has low predictive power (0.056 importance). This suggests
> that in Brazil's e-commerce market, customers leave bad reviews AND still
> return — or leave good reviews and never return. The decision to return
> is driven more by payment behaviour and geography than satisfaction scores.
> That's a counterintuitive finding worth discussing."*

---

## PHASE 5 — Streamlit Dashboard

### What you built:
An interactive web dashboard with:
- 5 KPI cards (total customers, champions count, at-risk count, churn rate, avg spend)
- Segment bar chart + revenue pie chart
- Recency vs Monetary scatter plot
- Monthly revenue trend (area chart)
- Churn probability distribution
- Segment filter table — filter any segment and see all customers in it

### Why Streamlit and not Power BI or Tableau?
> *"Streamlit lets me build a dashboard in pure Python — no separate tool licence,
> no drag-and-drop interface to learn. Since this project is code-first,
> keeping everything in Python made it easier to version-control on GitHub
> and for any technical interviewer to run locally. That said, in a company
> setting I'd use Power BI or Tableau for non-technical stakeholders —
> I know the tradeoffs."*

---

# PART 3 — COMMON INTERVIEW QUESTIONS WITH YOUR ANSWERS

---

## General Project Questions

**Q: Why did you choose this dataset?**
> *"Olist is a real company dataset with real messiness — nulls, multiple related tables,
> foreign keys, date parsing issues. It forces you to think like a data engineer,
> not just a data analyst. And the business problem — customer retention —
> is relevant to every e-commerce company in India. I can walk into any D2C,
> fintech, or retail interview and say 'I've solved this problem on real data.'"*

**Q: What was the hardest part of this project?**
> *"The churn model. I built it three times. The first two times I got
> suspiciously good results — AUC 1.0 and 0.995. Both were data leakage.
> Catching leakage requires you to deeply understand what information
> would realistically be available at prediction time. That discipline of
> thinking 'would I actually have this data when making a real prediction?'
> is something I now apply to every feature I create."*

**Q: What would you do differently if you had more time?**
> *"Three things. First, I'd try a cohort analysis — tracking the same group
> of customers week by week to see when they typically drop off.
> Second, I'd add product category as a feature — customers who buy electronics
> might behave differently from those who buy clothing.
> Third, I'd deploy the Streamlit app to Streamlit Cloud so it has a public URL —
> that makes it much easier to share with interviewers without them having
> to run it locally."*

**Q: How would this project work in a real company?**
> *"In a real company, this would be automated. The cleaning and RFM scripts
> would run on a schedule — daily or weekly — pulling fresh data from the
> database. The churn model would score new customers automatically.
> A marketing tool like Klaviyo or Mailchimp would read the segment labels
> and trigger the right email campaign for each segment automatically."*

---

## Technical Questions

**Q: What is the difference between precision and recall?**
> *"Precision is: of all customers I predicted as churned, how many actually churned?
> Recall is: of all customers who actually churned, how many did I catch?
> In churn prediction, recall matters more. It's worse to miss a churning customer
> (false negative — lose them forever) than to wrongly flag a retained customer
> (false positive — send them an unnecessary discount email)."*

**Q: Why did you use Random Forest and Gradient Boosting?**
> *"Both are ensemble methods — they combine many weak learners (decision trees)
> into one strong model. Random Forest builds trees independently and averages them —
> reduces variance. Gradient Boosting builds trees sequentially, each one correcting
> the errors of the previous — reduces bias. I trained both to compare, and let the
> AUC score decide the winner. Logistic Regression was included as a simple baseline
> to check whether complexity was adding value."*

**Q: What is the difference between supervised and unsupervised learning?**
> *"Supervised learning: you have labelled data — each row has an answer (churned: yes/no).
> The model learns from those labels. My churn model is supervised.
> Unsupervised learning: no labels — the model finds patterns on its own.
> K-Means clustering is unsupervised. RFM is actually a rule-based approach —
> neither supervised nor unsupervised."*

**Q: What is a confusion matrix?**
> *"A 2×2 table showing model performance:
> - Top-left (True Negative): predicted retained, actually retained ✅
> - Bottom-right (True Positive): predicted churned, actually churned ✅
> - Top-right (False Positive): predicted churned, actually retained ❌
> - Bottom-left (False Negative): predicted retained, actually churned ❌
> In my final model's confusion matrix, the model almost always predicted churned —
> because 96.5% of customers ARE churned. That's why AUC is more informative
> than accuracy for imbalanced datasets."*

**Q: What is overfitting?**
> *"Overfitting is when a model memorises the training data instead of learning
> general patterns. It performs excellently on training data but poorly on
> new unseen data. Signs: training accuracy 99%, test accuracy 65%.
> I prevented it by using a separate test set (20% held out), and by setting
> max_depth=8 on Random Forest to limit how complex each tree gets."*

**Q: What is the purpose of train/test split?**
> *"To simulate real-world performance. The model is trained on 80% of data
> and evaluated on the remaining 20% which it has never seen. If I evaluated
> on the same data I trained on, the model would look much better than it
> actually is — like a student who memorised past papers and gets tested
> on the same questions."*

**Q: Why did you use pd.qcut for RFM scoring?**
> *"qcut stands for quantile cut — it divides data into buckets with EQUAL
> numbers of customers in each. This ensures each score (1–5) has roughly
> the same number of customers. The alternative, cut, divides by equal
> VALUE ranges — which would create empty buckets if spending is skewed
> (and e-commerce spending is always very skewed)."*

**Q: What is the difference between mean and median? When do you use each?**
> *"Mean is the average — pulled by extreme values (outliers).
> Median is the middle value — not affected by outliers.
> In e-commerce data, a few customers spend BRL 10,000+ while most spend BRL 100.
> For reporting 'typical customer spend', median is more honest.
> For total revenue calculations, you need mean × count.
> I filled missing review scores with the median for this reason."*

---

## Pandas/Python Questions

**Q: What is the difference between merge and join in Pandas?**
> *"Both combine dataframes. merge() is more flexible — you can specify
> which columns to join on and what type of join (left, right, inner, outer).
> join() is a shortcut that joins on index by default. In this project
> I used merge() throughout because I needed to join on specific columns
> like order_id and customer_id."*

**Q: What is groupby and when do you use it?**
> *"groupby splits a dataframe into groups based on a column, applies a function,
> and combines the results. I used it constantly — grouping by customer_unique_id
> to get total spend per customer, grouping by order_id to sum payments,
> grouping by month to get monthly revenue. It's the most important Pandas
> function for any analyst."*

**Q: What does .fillna() do?**
> *"Fills missing (NaN) values with a specified value. I used it to fill
> missing review scores with the median, and missing delivery delay with 0.
> The choice of fill value matters — filling with 0 assumes no delay,
> filling with mean assumes average delay. You choose based on business logic."*

---

# PART 4 — NUMBERS TO MEMORISE
## Know these cold — they show you really built this

| Number | What it is |
|--------|-----------|
| 99,441 | Total orders in dataset |
| 93,349 | Unique customers |
| 110,197 | Rows in master_clean.csv after merge |
| 26 | Columns in master_clean.csv |
| 96,478 | Delivered orders (after filtering) |
| 93% | Customers who bought only once |
| 35,168 | Largest segment: Needs Attention |
| 6,492 | Champions count |
| 13,164 | At Risk customers |
| BRL 244 | Average spend of At Risk customers |
| BRL 3.9M+ | Estimated revenue at risk |
| 0.581 | Final churn model AUC (leakage-free) |
| 96.5% | Class imbalance — churned customers |
| 3 | Number of model iterations before clean result |
| 5 | Python files in the project |
| 9 | Number of CSV tables in Olist dataset |

---

# PART 5 — YOUR LEARNING FROM THIS PROJECT

These are things you genuinely learned — say them naturally:

1. **Data leakage is invisible until you look for it.**
   A perfect model score is a red flag, not a celebration.

2. **93% of the work is cleaning, merging, and understanding data.**
   The ML part took 1 hour. The data understanding took days.

3. **Business context shapes every technical decision.**
   Defining churn as "90 days" vs "180 days" changes everything.
   These decisions need business input, not just code.

4. **Class imbalance is the silent killer of classification models.**
   Always check your class distribution before training anything.

5. **A lower AUC can be more valuable than a higher one.**
   0.581 told a business story. 0.999 was a lie.

6. **Aggregate features can leak just as badly as direct features.**
   You must trace every feature back to the question: "Would I have this
   information before the event I'm predicting?"

7. **Visualisation is not decoration — it's communication.**
   The RFM scatter plot showed At Risk customers clustered at high spend
   and high recency in one glance. No table can do that.

---

# PART 6 — QUICK REVISION (Read the night before)

**Project in one sentence:**
Customer intelligence platform on 93k Olist customers — RFM segmentation + churn prediction + Streamlit dashboard.

**Biggest technical challenge:**
Data leakage — caught 3 times, fixed correctly on 3rd iteration.

**Biggest business insight:**
93% single-purchase churn is structural, not fixable with ML — needs loyalty programs.

**Tools used:**
Python, Pandas, NumPy, Scikit-learn, imbalanced-learn (SMOTE), Matplotlib, Seaborn, Plotly, Streamlit.

**Models trained:**
Logistic Regression, Random Forest, Gradient Boosting — GB won with AUC 0.581.

**Why AUC not accuracy:**
Dataset is 96.5% churned — accuracy is meaningless, AUC measures true separation ability.

**What is SMOTE:**
Synthetic Minority Oversampling — creates fake retained customers for training balance.
Applied ONLY to training data, never test data.

---

> **Final advice:**
> In every answer, connect the technical work back to a business outcome.
> Don't say "I used pd.qcut". Say "I scored customers 1-5 so the marketing team
> could prioritise their outreach budget."
> That's the difference between a data analyst and a Python programmer.
> You are a data analyst.

---

*Built with honesty, fixed with persistence, deployed with confidence.*
*— Your Olist Project, May 2026*
