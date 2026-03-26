# 🛒 LuLu UAE Retail Performance Dashboard

An executive-grade Streamlit dashboard for analyzing LuLu UAE retail transactional data — covering sales trends, city/zone performance, promo effectiveness, and payment behaviour.

---

## 📁 Project Structure

```
lulu_dashboard/
├── app.py                        # Main Streamlit application
├── lulu_uae_master_2000.csv      # Dataset (add this file!)
├── requirements.txt              # Python dependencies
├── .streamlit/
│   └── config.toml               # Dark theme configuration
└── README.md
```

---

## 🚀 Deploy on Streamlit Community Cloud (via GitHub)

### Step 1 — Upload to GitHub

1. Create a new GitHub repository (e.g. `lulu-dashboard`)
2. Upload all files from this folder **including the CSV**
3. Make sure the repo is **Public**

### Step 2 — Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **"New app"**
4. Fill in:
   - **Repository**: `your-username/lulu-dashboard`
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Click **Deploy!**

Your dashboard will be live in ~1 minute at:
`https://your-username-lulu-dashboard-app-xxxx.streamlit.app`

---

## 💻 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/your-username/lulu-dashboard.git
cd lulu-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

---

## 📊 Dashboard Features

| Section | Visuals |
|---|---|
| KPI Cards | Revenue, Units, Orders, Promo Rate, Basket Size, Avg Order Value |
| Sales Trend | Monthly line chart (Revenue / Qty / Orders toggle) |
| Payment Mix | Donut chart by payment method |
| City Performance | Horizontal bar + ranking table |
| Zone Analysis | Top 10 zones by revenue |
| Department Split | Pie chart by department |
| Promo Analysis | Bar chart by promo code type (Revenue / Qty / Usage) |
| Channel Comparison | In-Store vs Online App vs Web |
| Day of Week | Revenue heatbar across weekdays |
| Hour of Day | Revenue trend by hour |

### Sidebar Filters
- 🏙️ City
- 📡 Channel
- 📅 Month
- 🏷️ Department

---

## 🗂️ Dataset Fields Used

`order_id`, `order_datetime`, `channel`, `city`, `city_zone`, `department`,
`quantity`, `line_value_aed`, `promo_used`, `promo_code_type`,
`payment_method`, `basket_size_items`, `hour_of_day`, `day_of_week`, `order_month`

---

## 📦 Requirements

- Python 3.9+
- streamlit 1.35+
- pandas 2.2+
- plotly 5.22+
