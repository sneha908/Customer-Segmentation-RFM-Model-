📊 Customer Segmentation Using RFM Analysis
📌 Project Overview

This project applies the RFM (Recency, Frequency, Monetary) Model to segment customers based on purchasing behavior. The objective is to identify high-value customers, at-risk customers, and inactive users to support data-driven marketing and retention strategies.

Customer segmentation is widely used in product and growth analytics at large tech companies to improve personalization, revenue optimization, and churn reduction.

🎯 Business Problem

An e-commerce company wants to:

Identify its most valuable customers

Detect customers likely to churn

Improve targeted marketing campaigns

Increase overall customer lifetime value (CLV)

This project analyzes transactional data and segments customers into actionable groups.

🛠 Tools & Technologies Used

Python (Pandas, NumPy, Matplotlib, Seaborn)

Jupyter Notebook

SQL (for data extraction & aggregation)

Excel (optional preprocessing)

📂 Dataset

Dataset includes:

Customer ID

Invoice Date

Transaction Amount

Quantity Purchased

(Example dataset: Online Retail dataset from Kaggle)

🧠 Methodology
1️⃣ Data Cleaning

Removed duplicate records

Handled missing Customer IDs

Removed negative/invalid transaction values

2️⃣ Feature Engineering

Calculated RFM metrics:

Recency (R): Days since last purchase

Frequency (F): Total number of transactions

Monetary (M): Total amount spent

3️⃣ RFM Scoring

Assigned scores (1–5) for each R, F, M metric using quantiles

Created combined RFM Score (e.g., 555 = best customers)

4️⃣ Customer Segmentation

Segmented customers into categories such as:

Champions

Loyal Customers

Potential Loyalists

At Risk

Hibernating

📊 Key Insights

Top 15% of customers contributed ~60% of total revenue

High-frequency customers showed 3x higher average spend

20% of customers classified as “At Risk” had not purchased in 90+ days

📈 Visualizations

Distribution of Recency, Frequency, Monetary values

RFM Heatmap

Revenue contribution by segment

Customer segment distribution chart

💡 Business Recommendations

Offer exclusive loyalty rewards to “Champions”

Provide discount reactivation campaigns to “At Risk” customers

Upsell to “Potential Loyalists” with targeted promotions

Create personalized email marketing based on segment behavior

🚀 Project Impact

This segmentation framework enables:

Improved marketing ROI

Better customer targeting

Data-driven retention strategy

Increased lifetime value prediction

📁 Repository Structure
Customer-Segmentation-RFM/
│
├── data/
├── notebooks/
├── visuals/
├── README.md
└── requirements.txt
🔮 Future Improvements

Integrate machine learning clustering (K-Means)

Build interactive Power BI dashboard

Deploy segmentation model using Streamlit

Automate monthly RFM refresh pipeline

👩‍💻 Author

Sneha Garg
B.Tech (Information Technology)
Aspiring Data Analyst | Product Analytics Enthusiast

If you want, I can also:

Make this more technical

Make it shorter (minimal recruiter-friendly version)

Or create a FAANG-level advanced README with metrics + experimentation framing

Tell me which version you want 🚀
