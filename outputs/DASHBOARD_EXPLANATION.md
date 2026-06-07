# 📊 Dashboard Explanation Guide
## How to explain every chart to an interviewer, HR, or business team
### "What does this show and why does it matter?"

---

> **How to use this file:**
> Each section = one screenshot from your dashboard.
> For every chart: what it shows, what to say, what business decision it supports.
> Read this before any interview, demo, or LinkedIn presentation.

---

# SCREENSHOT 1 — The KPI Cards (Top of Dashboard)

## What you see:
Five number cards across the top:
- **Total Customers: 93,349**
- **Champions: 6,492** (7.0% of base)
- **At Risk: 13,164** (14.1% of base)
- **Churn Rate: 96.5%**
- **Avg Customer Spend: BRL 165**

---

## What this tells the business — say this:

> *"These five numbers are the executive summary of the entire platform.
> A CEO or business head should be able to look at this row and immediately
> know the health of their customer base — without reading a single report."*

### Breaking down each card:

**Total Customers: 93,349**
- This is the base — every analysis below is about these people.
- In an interview say: *"My analysis covers 93,349 unique customers
  across 2 years of real transaction data."*

**Champions: 6,492 (7%)**
- Only 7 out of every 100 customers are your best customers.
- These people buy recently, buy often, and spend the most.
- Business action: Protect them at all costs. VIP treatment, early sale access,
  personal thank-you emails.
- Say: *"Only 7% of the base drives the highest revenue —
  these are the customers you cannot afford to lose."*

**At Risk: 13,164 (14.1%)**
- 14 out of every 100 customers used to buy regularly but have gone quiet.
- They have HIGH spend history but haven't purchased recently.
- This is your most urgent segment — they still remember the brand.
- Business action: Send win-back campaigns, personalised discounts.
- Say: *"14% of the customer base is at risk of leaving permanently.
  These are valuable customers — average spend BRL 244 each —
  who haven't been heard from in a while."*

**Churn Rate: 96.5%**
- 96.5% of customers never came back after buying once.
- This is the central problem of the entire project.
- Say: *"This single number — 96.5% churn — is the reason this
  project exists. Almost every customer buys once and disappears."*

**Avg Customer Spend: BRL 165**
- The average customer spends BRL 165 total across all their orders.
- This helps calculate revenue impact of retention.
- Say: *"If we retained just 5% more customers, that's 4,667 extra customers
  × BRL 165 = BRL 770,000 in additional revenue."*

---

# SCREENSHOT 2 — Customer Segmentation (RFM Bar Chart + Pie Chart)

## What you see:
**Left — Horizontal bar chart:** Each segment and how many customers are in it.
**Right — Donut pie chart:** Revenue contribution of each segment.

---

## What the bar chart tells you:

| Segment | Customers | What it means |
|---------|-----------|---------------|
| Needs Attention | 35,168 | Biggest group — mid-range customers going cold |
| New Customers | ~14,980 | Recently acquired, haven't formed a habit yet |
| Loyal Customers | ~14,207 | Steady buyers — the reliable middle |
| At Risk | ~13,164 | High value, going silent — urgent to re-engage |
| Champions | 6,492 | Smallest but best — recent, frequent, high spend |
| Lost | 6,316 | Gone — too long since last purchase |
| Promising | 3,022 | Small but recent — can be upsold |

### What to say about the bar chart:
> *"The bar chart immediately shows that Needs Attention is the biggest segment —
> 35,000 customers. That's 38% of your base going cold.
> But notice Champions is only 6,492 — just 7%.
> The business should be asking: how do we move Needs Attention customers
> into the Loyal or Champions bucket?"*

---

## What the pie chart tells you:

The pie shows REVENUE share — not customer count.

- **At Risk: 38.4%** of total revenue came from At Risk customers
- **Loyal Customers: 35.3%** of revenue
- **Champions: 24.3%** of revenue

### The most important insight from this chart:
> *"At Risk customers — who are going silent — account for 38.4% of
> all revenue generated on the platform. That is the highest share of any segment.
> If these customers leave permanently, the business loses over a third of its revenue.
> This makes the At Risk segment the highest business priority — not Champions,
> not New Customers. At Risk."*

### Why this is powerful to say in an interview:
This shows you understand that **count and revenue are different**.
35,168 Needs Attention customers exist, but At Risk customers generate more money.
A junior analyst looks at counts. A good analyst looks at revenue impact.

---

# SCREENSHOT 3 — Recency vs Total Spend Scatter + Avg Spend Bar Chart

## What you see:
**Left — Scatter plot:** Every customer plotted — X axis = how long ago they last bought (recency), Y axis = total money they spent.
**Right — Bar chart:** Average spend by segment, sorted lowest to highest.

---

## What the scatter plot tells you:

Each dot = one customer. Color = their segment.

**Look at the LEFT side of the scatter (low recency = recently bought):**
- Purple dots (Champions) cluster here — recent AND high spend.
- Green dots (New Customers, Loyal) also here.
- These are your healthy, active customers.

**Look at the RIGHT side (high recency = bought long ago):**
- Orange dots (At Risk) stretch far right — they spent a lot historically
  but haven't returned in 300-600 days.
- This is the visual proof of the At Risk problem.

**The cluster of orange dots at recency 600-700:**
- These customers spent reasonable amounts but haven't bought in nearly 2 years.
- They are likely permanently lost.

### What to say about the scatter:
> *"This scatter plot tells the retention story visually.
> The healthy customers cluster on the left — recent purchases, varied spend.
> The At Risk cluster on the right shows customers who once spent well
> but have been silent for up to 600 days. You can literally see
> the churn problem in this chart."*

---

## What the average spend bar chart tells you:

**Champions: BRL 312** — highest spender by far.
**At Risk: BRL 244** — second highest. These are valuable people going cold.
**Loyal Customers: BRL 207** — solid, consistent spenders.
**Promising & Lost: BRL 50-55** — low spend, less urgent.

### What to say:
> *"Average spend confirms what the pie chart suggested — At Risk customers
> are your second most valuable segment per person. At BRL 244 average,
> they outspend Loyal Customers. A targeted win-back campaign for 13,164
> at-risk customers is the single highest-ROI marketing action this business
> could take."*

---

# SCREENSHOT 4 — Revenue Trend Over Time (Area Chart)

## What you see:
Monthly revenue from January 2017 to August 2018, shown as a filled area chart.

---

## What this chart tells you:

**Jan 2017 — Jun 2017: Slow growth**
- Revenue around BRL 200k–700k per month.
- Olist was still growing its seller and customer base.

**Jul 2017 — Oct 2017: Rapid growth**
- Revenue jumps from BRL 700k to BRL 1M+.
- Business is scaling, more sellers joining, more customers buying.

**November 2017: Spike to BRL 1.5M**
- This is Black Friday / Cyber Monday effect.
- Brazilian e-commerce has a major shopping peak in November.
- Say: *"The November 2017 spike is clearly Black Friday — a 50% jump
  in a single month. This is a predictable seasonal pattern the business
  can prepare inventory and logistics for every year."*

**Jan 2018 onwards: Plateau around BRL 1.2–1.5M**
- Growth has flattened. Revenue is stable but not growing.
- This is the mature phase — customer acquisition is slowing,
  retention becomes more important than acquisition.

### What to say about this chart:
> *"The revenue trend shows three phases: early growth, rapid scaling,
> and plateau. The plateau from early 2018 is significant —
> it means Olist can no longer rely on new customer acquisition to grow.
> This is exactly when retention analytics like RFM and churn prediction
> become critical business tools. You stop fishing for new customers
> and start protecting the ones you have."*

### Bonus interview insight:
> *"The November 2017 Black Friday spike also gives us a natural experiment —
> did customers acquired in November (during a discount) have worse retention
> than customers acquired in regular months? That's a follow-up analysis
> I would love to do with more time."*

---

# SCREENSHOT 5 — Churn Prediction Model (Donut + Histogram)

## What you see:
**Left — Donut chart:** 96.5% Churned vs 3.47% Retained.
**Right — Histogram:** Distribution of predicted churn probabilities for each customer.

---

## What the donut chart tells you:

Of all customers who have been with the platform for more than 90 days:
- **96.5% made only one purchase and never returned** — churned.
- **3.47% came back and bought again** — retained.

### What to say:
> *"This donut is the most important chart in the entire project.
> It shows that Olist has a near-total single-purchase problem.
> Out of every 100 customers, 96 buy once and leave.
> Only 4 ever come back.
> This is not a data quality issue — it's a structural business problem
> that no amount of better delivery times or nicer packaging will fix alone."*

---

## What the histogram tells you:

The X axis is the model's predicted probability that a customer will churn.
The Y axis is how many customers got that probability score.

**What you see:**
- The orange bars (churned customers) are concentrated at 0.6–0.9 probability.
- The green bars (retained customers) are very small and flat across all values.
- The model is predicting most customers as high churn probability (0.7–0.85).

### What this means:
> *"The histogram shows the model's uncertainty. Most customers score
> between 0.65 and 0.85 churn probability — the model is not making
> crisp 0% or 100% predictions. This reflects the genuine difficulty
> of the problem. The first-order experience alone doesn't sharply
> separate churners from returners — which is exactly what
> the AUC of 0.581 already told us mathematically.
> The chart visualises that same insight."*

### For business use:
> *"In a real deployment, the business would set a threshold —
> say, flag every customer above 0.75 churn probability for
> a re-engagement email. That would catch most churners
> while keeping the campaign list manageable."*

---

# SCREENSHOT 6 — Explore Customers by Segment (Interactive Table)

## What you see:
A dropdown to select any segment, and a searchable table showing:
customer ID, recency, frequency, monetary value, RFM score, and segment label.

Currently showing All 93,349 customers, sorted by highest monetary value.

---

## What this tells the business:

**Top row:** Customer `f0767ae...` — recency 107 days, frequency 1, monetary BRL 3,979.55, score 14, segment: Champions.

This means:
- Last bought 107 days ago (relatively recent)
- Only bought once — but spent BRL 3,979 in that one purchase
- Scored 14 out of 15 on RFM — nearly perfect
- Classified as Champion

**Why this is interactive and valuable:**
The marketing team can:
1. Select "At Risk" from the dropdown
2. See all 13,164 at-risk customers
3. Export this list
4. Upload it directly to their email marketing tool (Mailchimp, Klaviyo)
5. Send targeted win-back campaigns

### What to say about this table:
> *"This table is where the analysis becomes actionable.
> Every chart above gives insight. This table gives a list.
> A marketing manager can filter to 'At Risk', export those 13,164 customer IDs,
> and within an hour have a targeted campaign running.
> That's the bridge between data analysis and business impact."*

### Why the customer IDs are hashed (look like random letters):
> *"Olist anonymised their customer IDs for privacy — a standard practice
> in public datasets. In a real company system, these would be real email
> addresses or CRM IDs that map directly to marketing tools."*

---

# HOW TO PRESENT ALL 6 SCREENS IN ONE NARRATIVE

If someone asks you to walk them through the dashboard, use this flow:

---

**Step 1 — Start with the problem (KPI cards)**
> *"The first thing you see is the problem. 96.5% churn rate.
> That's why we built this. Now let's understand WHO those customers are."*

**Step 2 — Show the segments (bar chart + pie)**
> *"RFM analysis splits 93,000 customers into 7 groups.
> The bar chart shows size. The pie chart shows revenue.
> The crucial insight: At Risk customers are 14% of the base
> but 38% of total revenue. That's where the money is."*

**Step 3 — Show the spend patterns (scatter + avg spend bar)**
> *"The scatter plot shows the churn problem visually —
> orange At Risk customers stretching 400-600 days to the right.
> The bar chart confirms At Risk spend BRL 244 on average —
> second highest segment. High value, going silent."*

**Step 4 — Show the growth story (revenue trend)**
> *"Revenue grew 7x from Jan 2017 to Nov 2017.
> Then plateaued. That plateau is why retention matters now —
> the easy acquisition growth is over."*

**Step 5 — Show the model (churn donut + histogram)**
> *"The churn model confirms what the data already suggested.
> 96.5% of customers with 90+ day history never returned.
> The histogram shows most customers score 70-85% churn probability —
> the model is honest about its uncertainty."*

**Step 6 — Show the action tool (segment table)**
> *"Finally, this table is where insight becomes action.
> Filter any segment, get the customer list, run the campaign.
> Data analysis is only valuable when it changes what the business does next."*

---

# ONE-LINE SUMMARIES FOR QUICK REFERENCE

| Screenshot | One line to say |
|-----------|----------------|
| KPI Cards | "96.5% churn — this is the problem we're solving." |
| Segment Bar | "38% of customers need attention — they're the biggest group going cold." |
| Revenue Pie | "At Risk customers drive 38.4% of revenue — the highest of any segment." |
| Scatter Plot | "You can see the churn problem — orange dots stretching 600 days right." |
| Avg Spend Bar | "At Risk customers spend BRL 244 — second highest. Valuable and leaving." |
| Revenue Trend | "7x growth then plateau — retention is now more important than acquisition." |
| Churn Donut | "96.5% never came back. Structural problem, not operational." |
| Histogram | "Most customers score 70-85% churn probability — model is honest." |
| Segment Table | "Filter any segment, get the list, run the campaign. Insight → action." |

---

*The dashboard doesn't just show data. It tells a story with a beginning (the problem), a middle (who and why), and an end (what to do about it).*

*That is what data analysis is for.*
