import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LuLu UAE Retail Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CUSTOM CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .main { background-color: #0a0f1e; }
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }

    /* KPI cards */
    .kpi-card {
        background: #111827;
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 14px;
        padding: 20px 22px;
        border-top: 3px solid;
        text-align: left;
    }
    .kpi-icon { font-size: 24px; }
    .kpi-value {
        font-family: 'Syne', sans-serif;
        font-size: 28px; font-weight: 800;
        color: #f0f4ff; margin: 6px 0 2px;
        letter-spacing: -0.5px;
    }
    .kpi-label { font-size: 12px; color: #8892a4; font-weight: 500; }
    .kpi-sub   { font-size: 11px; color: #4ade80; margin-top: 5px; }

    /* Section headers */
    .section-title {
        font-family: 'Syne', sans-serif;
        font-size: 13px; font-weight: 700;
        color: #8892a4; text-transform: uppercase;
        letter-spacing: 1.2px; margin: 18px 0 8px;
        border-bottom: 1px solid rgba(255,255,255,0.06);
        padding-bottom: 6px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #111827;
        border-right: 1px solid rgba(255,255,255,0.06);
    }
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stMultiSelect label {
        color: #8892a4 !important; font-size: 12px !important;
    }

    /* Hide default streamlit branding */
    #MainMenu {visibility:hidden;}
    footer {visibility:hidden;}
    header {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ── LOAD DATA ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("lulu_uae_master_2000.csv")
    df["order_datetime"] = pd.to_datetime(df["order_datetime"])
    return df

df_raw = load_data()

# ── PLOTLY THEME ──────────────────────────────────────────────────────────────
CHART_BG   = "#111827"
PAPER_BG   = "#111827"
FONT_COLOR = "#8892a4"
ACCENT     = "#e8b86d"
COLORS     = ["#e8b86d","#4fc3f7","#81c784","#f48fb1","#ce93d8","#ffb74d","#80cbc4","#ef9a9a"]

def chart_layout(fig, title="", height=350):
    fig.update_layout(
        title=dict(text=title, font=dict(family="Syne", size=14, color="#f0f4ff"), x=0),
        paper_bgcolor=PAPER_BG, plot_bgcolor=CHART_BG,
        font=dict(family="DM Sans", color=FONT_COLOR, size=12),
        height=height, margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        xaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(255,255,255,0.05)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(255,255,255,0.05)"),
    )
    return fig

# ── SIDEBAR FILTERS ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🛒 LuLu UAE")
    st.markdown("**Retail Intelligence Dashboard**")
    st.markdown("---")
    st.markdown("### Filters")

    cities = ["All"] + sorted(df_raw["city"].dropna().unique().tolist())
    sel_city = st.selectbox("🏙️ City", cities)

    channels = ["All"] + sorted(df_raw["channel"].dropna().unique().tolist())
    sel_channel = st.selectbox("📡 Channel", channels)

    months = ["All"] + sorted(df_raw["order_month"].dropna().unique().tolist())
    sel_month = st.selectbox("📅 Month", months)

    depts = ["All"] + sorted(df_raw["department"].dropna().unique().tolist())
    sel_dept = st.selectbox("🏷️ Department", depts)

    st.markdown("---")
    st.caption("Dataset: 2,000 transactions · Apr–Oct 2025")

# ── APPLY FILTERS ─────────────────────────────────────────────────────────────
df = df_raw.copy()
if sel_city    != "All": df = df[df["city"]         == sel_city]
if sel_channel != "All": df = df[df["channel"]       == sel_channel]
if sel_month   != "All": df = df[df["order_month"]   == sel_month]
if sel_dept    != "All": df = df[df["department"]     == sel_dept]

# ── HEADER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='display:flex;align-items:center;gap:14px;margin-bottom:8px'>
  <div style='background:#e8b86d;color:#0a0f1e;font-family:Syne,sans-serif;font-weight:800;
              font-size:20px;width:48px;height:48px;border-radius:12px;
              display:flex;align-items:center;justify-content:center'>LU</div>
  <div>
    <div style='font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#f0f4ff;
                letter-spacing:-0.3px'>LuLu UAE — Retail Performance</div>
    <div style='color:#8892a4;font-size:13px'>Executive Intelligence Dashboard · FY 2025</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Key Performance Indicators</div>', unsafe_allow_html=True)

total_rev    = df["line_value_aed"].sum()
total_qty    = df["quantity"].sum()
total_orders = df["order_id"].nunique()
promo_rate   = df["promo_used"].mean() * 100
avg_basket   = df["basket_size_items"].mean()
avg_order_val= total_rev / total_orders if total_orders else 0

k1, k2, k3, k4, k5, k6 = st.columns(6)

def kpi(col, icon, value, label, sub, color):
    col.markdown(f"""
    <div class="kpi-card" style="border-top-color:{color}">
      <div class="kpi-icon">{icon}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-label">{label}</div>
      <div class="kpi-sub">{sub}</div>
    </div>""", unsafe_allow_html=True)

kpi(k1,"💰", f"AED {total_rev/1e6:.2f}M",  "Total Revenue",    "↑ All channels",     "#e8b86d")
kpi(k2,"📦", f"{total_qty:,}",              "Units Sold",       "Across all SKUs",    "#4fc3f7")
kpi(k3,"🛒", f"{total_orders:,}",           "Total Orders",     "Unique transactions","#81c784")
kpi(k4,"🎟️", f"{promo_rate:.1f}%",          "Promo Adoption",   "Promo-driven orders","#f48fb1")
kpi(k5,"🧺", f"{avg_basket:.1f}",           "Avg Basket Size",  "Items per order",    "#ce93d8")
kpi(k6,"💳", f"AED {avg_order_val:.0f}",    "Avg Order Value",  "Revenue per order",  "#ffb74d")

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 1: TREND + PAYMENT ────────────────────────────────────────────────────
st.markdown('<div class="section-title">Sales Trends & Payment Behaviour</div>', unsafe_allow_html=True)
col1, col2 = st.columns([2, 1])

with col1:
    trend_metric = st.radio("Trend Metric", ["Revenue","Quantity","Orders"], horizontal=True, key="trend")
    monthly = df.groupby("order_month").agg(
        Revenue=("line_value_aed","sum"),
        Quantity=("quantity","sum"),
        Orders=("order_id","count")
    ).reset_index().sort_values("order_month")
    monthly["Month"] = monthly["order_month"].str[5:]  # MM portion

    y_col = {"Revenue":"Revenue","Quantity":"Quantity","Orders":"Orders"}[trend_metric]
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(
        x=monthly["order_month"], y=monthly[y_col],
        mode="lines+markers",
        line=dict(color=ACCENT, width=2.5),
        marker=dict(size=7, color=ACCENT),
        fill="tozeroy",
        fillcolor="rgba(232,184,109,0.12)",
        name=trend_metric,
    ))
    chart_layout(fig_trend, f"📈 Monthly {trend_metric} Trend", height=320)
    fig_trend.update_xaxes(tickangle=-30)
    st.plotly_chart(fig_trend, use_container_width=True)

with col2:
    pay = df.groupby("payment_method").agg(Count=("order_id","count")).reset_index()
    fig_pay = px.pie(pay, names="payment_method", values="Count",
                     hole=0.65, color_discrete_sequence=COLORS)
    fig_pay.update_traces(textposition="outside", textinfo="label+percent",
                          marker=dict(line=dict(color=CHART_BG, width=2)))
    chart_layout(fig_pay, "💳 Payment Method Mix", height=320)
    st.plotly_chart(fig_pay, use_container_width=True)

# ── ROW 2: CITY + ZONE + DEPT ────────────────────────────────────────────────
st.markdown('<div class="section-title">City, Zone & Department Performance</div>', unsafe_allow_html=True)
col3, col4, col5 = st.columns(3)

with col3:
    city_data = df.groupby("city").agg(Revenue=("line_value_aed","sum")).reset_index().sort_values("Revenue")
    fig_city = px.bar(city_data, x="Revenue", y="city", orientation="h",
                      color="Revenue", color_continuous_scale=["rgba(232,184,109,0.3)", ACCENT])
    fig_city.update_coloraxes(showscale=False)
    fig_city.update_traces(marker_cornerradius=5)
    chart_layout(fig_city, "🏙️ Revenue by City", height=360)
    fig_city.update_xaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_city, use_container_width=True)

with col4:
    zone_data = df.groupby("city_zone").agg(Revenue=("line_value_aed","sum")).reset_index() \
                  .sort_values("Revenue", ascending=False).head(10).sort_values("Revenue")
    fig_zone = px.bar(zone_data, x="Revenue", y="city_zone", orientation="h",
                      color="Revenue", color_continuous_scale=["rgba(79,195,247,0.25)","#4fc3f7"])
    fig_zone.update_coloraxes(showscale=False)
    fig_zone.update_traces(marker_cornerradius=5)
    chart_layout(fig_zone, "📍 Top 10 Zones by Revenue", height=360)
    fig_zone.update_xaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_zone, use_container_width=True)

with col5:
    dept_data = df.groupby("department").agg(Revenue=("line_value_aed","sum")).reset_index()
    fig_dept = px.pie(dept_data, names="department", values="Revenue",
                      hole=0.6, color_discrete_sequence=COLORS)
    fig_dept.update_traces(textposition="outside", textinfo="label+percent",
                           marker=dict(line=dict(color=CHART_BG, width=2)))
    chart_layout(fig_dept, "🏷️ Department Revenue Split", height=360)
    st.plotly_chart(fig_dept, use_container_width=True)

# ── ROW 3: PROMO + CHANNEL ────────────────────────────────────────────────────
st.markdown('<div class="section-title">Promo Effectiveness & Channel Performance</div>', unsafe_allow_html=True)
col6, col7 = st.columns(2)

with col6:
    promo_metric = st.radio("Promo Metric", ["Revenue","Quantity","Usage Count"], horizontal=True, key="promo")
    promo_df = df[df["promo_used"] == 1].groupby("promo_code_type").agg(
        Revenue=("line_value_aed","sum"),
        Quantity=("quantity","sum"),
        Usage_Count=("order_id","count")
    ).reset_index()

    y_map = {"Revenue":"Revenue","Quantity":"Quantity","Usage Count":"Usage_Count"}
    y_col_p = y_map[promo_metric]
    fig_promo = px.bar(promo_df.sort_values(y_col_p, ascending=False),
                       x="promo_code_type", y=y_col_p,
                       color="promo_code_type", color_discrete_sequence=COLORS)
    fig_promo.update_traces(marker_cornerradius=8, showlegend=False)
    chart_layout(fig_promo, "🎟️ Promo Code Type Analysis", height=340)
    fig_promo.update_xaxes(title="Promo Type")
    if promo_metric == "Revenue":
        fig_promo.update_yaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_promo, use_container_width=True)

with col7:
    chan_data = df.groupby("channel").agg(
        Revenue=("line_value_aed","sum"),
        Orders=("order_id","count"),
        Quantity=("quantity","sum")
    ).reset_index()
    fig_chan = go.Figure()
    for i, row in chan_data.iterrows():
        fig_chan.add_trace(go.Bar(
            name=row["channel"], x=[row["channel"]],
            y=[row["Revenue"]], marker_color=COLORS[i],
            text=[f"AED {row['Revenue']/1e3:.0f}K"], textposition="outside",
        ))
    fig_chan.update_layout(barmode="group", showlegend=True)
    fig_chan.update_traces(marker_cornerradius=8, width=0.4)
    chart_layout(fig_chan, "📡 Channel Revenue Comparison", height=340)
    fig_chan.update_yaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_chan, use_container_width=True)

# ── ROW 4: DOW + HOUR ────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Temporal Patterns</div>', unsafe_allow_html=True)
col8, col9 = st.columns(2)

with col8:
    order_map = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    dow = df.groupby("day_of_week").agg(Revenue=("line_value_aed","sum")).reset_index()
    dow["sort_key"] = dow["day_of_week"].map(lambda x: order_map.index(x) if x in order_map else 9)
    dow = dow.sort_values("sort_key")
    max_rev = dow["Revenue"].max()
    dow["color"] = dow["Revenue"].apply(lambda v: ACCENT if v == max_rev else "rgba(232,184,109,0.35)")
    fig_dow = go.Figure(go.Bar(
        x=dow["day_of_week"], y=dow["Revenue"],
        marker_color=dow["color"], text=dow["Revenue"].apply(lambda v: f"AED {v/1e3:.0f}K"),
        textposition="outside",
    ))
    fig_dow.update_traces(marker_cornerradius=8)
    chart_layout(fig_dow, "📅 Revenue by Day of Week", height=320)
    fig_dow.update_yaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_dow, use_container_width=True)

with col9:
    hour = df.groupby("hour_of_day").agg(Revenue=("line_value_aed","sum"), Orders=("order_id","count")).reset_index()
    fig_hour = go.Figure()
    fig_hour.add_trace(go.Scatter(
        x=hour["hour_of_day"], y=hour["Revenue"],
        mode="lines+markers", line=dict(color="#4fc3f7", width=2.5),
        marker=dict(size=6, color="#4fc3f7"), fill="tozeroy",
        fillcolor="rgba(79,195,247,0.12)", name="Revenue",
    ))
    chart_layout(fig_hour, "⏰ Revenue by Hour of Day", height=320)
    fig_hour.update_xaxes(title="Hour", tickvals=list(range(0,24,2)))
    fig_hour.update_yaxes(tickprefix="AED ", tickformat=".0s")
    st.plotly_chart(fig_hour, use_container_width=True)

# ── ROW 5: CITY RANKING TABLE ────────────────────────────────────────────────
st.markdown('<div class="section-title">City Performance Ranking</div>', unsafe_allow_html=True)
city_table = df.groupby("city").agg(
    Revenue=("line_value_aed","sum"),
    Orders=("order_id","count"),
    Units=("quantity","sum"),
    Avg_Order=("line_value_aed","mean"),
    Promo_Rate=("promo_used","mean"),
).reset_index().sort_values("Revenue", ascending=False).reset_index(drop=True)

city_table.index += 1
city_table["Revenue"]    = city_table["Revenue"].apply(lambda v: f"AED {v:,.0f}")
city_table["Avg_Order"]  = city_table["Avg_Order"].apply(lambda v: f"AED {v:,.0f}")
city_table["Promo_Rate"] = city_table["Promo_Rate"].apply(lambda v: f"{v*100:.1f}%")
city_table.columns       = ["City","Revenue","Orders","Units","Avg Order","Promo Rate"]

st.dataframe(city_table, use_container_width=True, height=280)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#8892a4;font-size:12px'>"
    "LuLu UAE Retail Intelligence · Built with Streamlit · Dataset: 2,000 Transactions · Apr–Oct 2025"
    "</div>",
    unsafe_allow_html=True
)
