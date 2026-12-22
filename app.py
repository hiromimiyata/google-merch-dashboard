import streamlit as st
import pandas as pd
import plotly.express as px

# Must be the first Streamlit command: use the full screen width
st.set_page_config(page_title="Satellite Studio · by Hiromi Miyata", layout="wide")

# ===== GOOGLE COLORS =====
BLUE = "#4285F4"
RED = "#EA4335"
YELLOW = "#FBBC05"
GREEN = "#34A853"
GRAY = "#DADCE0"
TEXT = "#202124"
SUBTEXT = "#5F6368"
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"

# ===== CUSTOM CSS: cards, fonts, spacing =====
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, .stApp, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #F1F3F4; }
.block-container { padding-top: 1.6rem; padding-bottom: 2rem; max-width: 1500px; }
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }

/* White rounded cards (any container with key starting with "card") */
[class*="st-key-card"] {
  background: #FFFFFF;
  border-radius: 22px;
  padding: 20px 22px 14px 22px;
  box-shadow: 0 1px 2px rgba(60,64,67,0.06), 0 4px 16px rgba(60,64,67,0.06);
}

/* Equal-height cards in each row */
[data-testid="stColumn"] > [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"] { height: 100%; }
[data-testid="stColumn"] [class*="st-key-card"] { height: 100%; }

/* Header */
.topbar { display:flex; justify-content:space-between; align-items:center;
  background:#FFFFFF; border-radius:999px; padding:12px 22px; margin-bottom:22px;
  box-shadow: 0 1px 2px rgba(60,64,67,0.06), 0 4px 16px rgba(60,64,67,0.06); }
.brand { display:flex; align-items:center; gap:6px; font-weight:700; font-size:20px; color:#202124; }
.brand .dot { width:11px; height:11px; border-radius:50%; display:inline-block; }
.brand-name { margin-left:8px; }
.pill { background:#F1F3F4; border-radius:999px; padding:8px 16px; font-size:14px; color:#5F6368; }
.pill-dark { background:#202124; color:#FFFFFF; }
.page-title { font-size:38px; font-weight:500; color:#202124; letter-spacing:-0.5px; margin:4px 0 2px 4px; }
.page-sub { font-size:15px; color:#5F6368; margin:0 0 20px 4px; }

/* KPI cards */
.kpi-top { display:flex; align-items:center; gap:14px; }
.kpi-icon { width:46px; height:46px; border-radius:50%; display:flex; align-items:center;
  justify-content:center; color:#FFFFFF; font-weight:700; font-size:19px; }
.kpi-label { font-size:15px; color:#5F6368; line-height:1.25; }
.kpi-value { font-size:40px; font-weight:600; color:#202124; letter-spacing:-1px; margin:16px 0 2px 0; }
.kpi-sub { font-size:13px; color:#5F6368; margin-bottom:6px; }

/* Card titles */
.card-title { font-size:19px; font-weight:600; color:#202124; }
.card-sub { font-size:13px; color:#5F6368; margin-bottom:4px; }

/* Funnel bars */
.fn-big { font-size:44px; font-weight:600; color:#202124; letter-spacing:-1px; margin-top:10px; }
.fn-big-sub { font-size:13px; color:#5F6368; margin-bottom:10px; }
.fn-row { margin:16px 0; }
.fn-head { display:flex; justify-content:space-between; font-size:14px; color:#5F6368; margin-bottom:7px; }
.fn-head b { color:#202124; }
.fn-track { height:12px; background:#F1F3F4; border-radius:999px; overflow:hidden; }
.fn-fill { height:100%; border-radius:999px; }

/* Recommendations */
.rec { display:flex; gap:12px; margin:12px 0; align-items:flex-start; }
.rec-num { min-width:28px; height:28px; border-radius:50%; color:#FFFFFF; font-weight:600;
  font-size:13px; display:flex; align-items:center; justify-content:center; }
.rec-title { font-weight:600; color:#202124; font-size:14px; }
.rec-text { color:#5F6368; font-size:13px; line-height:1.45; }

/* Small captions under charts */
.insight { font-size:13px; color:#5F6368; border-top:1px solid #F1F3F4; padding-top:8px; }
</style>
""", unsafe_allow_html=True)


# ===== SMALL HELPERS =====
def html(s):
    st.markdown(s, unsafe_allow_html=True)


def card_title(title, sub=""):
    html(f'<div class="card-title">{title}</div><div class="card-sub">{sub}</div>')


def insight(text):
    html(f'<div class="insight">{text}</div>')


def style(fig, height=300):
    """Shared clean look for every Plotly chart."""
    fig.update_layout(
        height=height,
        margin=dict(l=0, r=0, t=10, b=0),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT, color=TEXT, size=12),
        showlegend=False,
        barcornerradius=8,
        hoverlabel=dict(bgcolor="white", font_family=FONT),
    )
    fig.update_xaxes(showgrid=False, linecolor=GRAY, title_font_color=SUBTEXT)
    fig.update_yaxes(gridcolor="#F1F3F4", zeroline=False, title_font_color=SUBTEXT)
    return fig


def show(fig):
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


# ===== LOAD + CLEAN DATA =====
@st.cache_data
def load_data():
    events = pd.read_csv('events1.csv')
    items = pd.read_csv('items.csv')
    users = pd.read_csv('users.csv')

    # events + items (item_id <-> id), then events + users (user_id <-> id)
    merged = pd.merge(events, items, left_on='item_id', right_on='id', how='left')
    merged = merged.drop(columns='id')
    merged2 = pd.merge(merged, users, left_on='user_id', right_on='id', how='left')
    merged2 = merged2.drop(columns='id')

    merged2['country'] = merged2['country'].fillna('Unknown')
    merged2 = merged2.drop(columns='variant')
    merged2 = merged2.rename(columns={'date_x': 'event_date', 'date_y': 'user_date'})
    merged2['event_date'] = pd.to_datetime(merged2['event_date'])
    merged2['user_date'] = pd.to_datetime(merged2['user_date'])
    return merged2


merged2 = load_data()

# ===== CALCULATIONS =====
purchases = merged2[merged2['type'] == 'purchase'].copy()
result = purchases.groupby('category')['price_in_usd'].sum().sort_values(ascending=False)

# KPIs
total_revenue = purchases['price_in_usd'].sum()
number_of_purchases = len(purchases)
funnel = merged2.groupby('type')['ga_session_id'].nunique()
conversion_rate = funnel['purchase'] / funnel['add_to_cart']
top_category = result.index[0]
top_share = result.iloc[0] / total_revenue
top_vs_next = result.iloc[0] / result.iloc[1]

# Daily revenue
purchases['day'] = purchases['event_date'].dt.normalize()
purchase_date = purchases.groupby('day')['price_in_usd'].sum()
peak_day = purchase_date.idxmax()

# Conversion by device
conversion = merged2.groupby(['device', 'type'])['ga_session_id'].nunique().unstack()
device_rate = conversion['purchase'] / conversion['add_to_cart']

# Countries
country_revenue = purchases.groupby('country')['price_in_usd'].sum().sort_values(ascending=False).head(10)
us_vs_next = country_revenue.iloc[0] / country_revenue.iloc[1]

# Top apparel
apparel_result = (purchases[purchases['category'] == 'Apparel']
                  .groupby('name')['price_in_usd'].sum().sort_values(ascending=False))

# Product drop-off tables
dropoff = merged2.groupby(['name', 'type']).size().unstack().fillna(0)
dropoff['purchase_rate'] = dropoff['purchase'] / dropoff['add_to_cart']

zero_checkout = (dropoff.query('add_to_cart > 500')
                 .sort_values(by='purchase_rate', ascending=True)
                 [['add_to_cart', 'begin_checkout', 'purchase', 'purchase_rate']].head(15))

abandoned = dropoff.query('begin_checkout > 0').copy()
abandoned['checkout_rate'] = abandoned['purchase'] / abandoned['begin_checkout']
abandoned['abandoned'] = abandoned['begin_checkout'] - abandoned['purchase']
abandoned = (abandoned.sort_values(by='abandoned', ascending=False)
             [['add_to_cart', 'begin_checkout', 'purchase', 'abandoned', 'checkout_rate']].head(15))


# ===== HEADER =====
html(
    '<div class="topbar">'
    '<div class="brand">'
    f'<span class="dot" style="background:{BLUE}"></span>'
    f'<span class="dot" style="background:{RED}"></span>'
    f'<span class="dot" style="background:{YELLOW}"></span>'
    f'<span class="dot" style="background:{GREEN}"></span>'
    '<span class="brand-name">Satellite Studio · by Hiromi Miyata</span>'
    '</div>'
    '<div style="display:flex; gap:8px;">'
    '<span class="pill pill-dark">Dashboard</span>'
    '<span class="pill">Nov 2020 – Jan 2021</span>'
    '</div>'
    '</div>'
)
html('<div class="page-title">Google Merchandise Store: Revenue Analysis</div>'
     '<div class="page-sub">How can the Google Merch Store increase revenue?</div>')


# ===== ROW 1: KPI CARDS =====
def kpi(key, icon, color, label, value, sub):
    with st.container(key=key):
        html(
            '<div class="kpi-top">'
            f'<div class="kpi-icon" style="background:{color}">{icon}</div>'
            f'<div class="kpi-label">{label}</div>'
            '</div>'
            f'<div class="kpi-value">{value}</div>'
            f'<div class="kpi-sub">{sub}</div>'
        )


k1, k2, k3, k4 = st.columns(4)
with k1:
    kpi("card_kpi1", "$", BLUE, "Total<br>Revenue", f"${total_revenue:,}", "All purchases, USD")
with k2:
    kpi("card_kpi2", "#", GREEN, "Items<br>Sold", f"{number_of_purchases:,}", "Purchased items")
with k3:
    kpi("card_kpi3", "%", RED, "Cart-to-Purchase<br>Conversion", f"{conversion_rate:.1%}", "Sessions with a purchase")
with k4:
    kpi("card_kpi4", "★", YELLOW, "Top<br>Category", top_category, f"{top_share:.0%} of all revenue")

st.write("")

# ===== ROW 2: CATEGORY DONUT · DAILY TREND · FUNNEL =====
c1, c2, c3 = st.columns([1, 1.6, 1])

with c1:
    with st.container(key="card_category"):
        card_title("Revenue by Category", "Share of total revenue")
        top4 = result.head(4)
        donut = pd.concat([top4, pd.Series({'Other': result.iloc[4:].sum()})]).reset_index()
        donut.columns = ['category', 'revenue']
        fig = px.pie(donut, names='category', values='revenue', hole=0.72,
                     color_discrete_sequence=[BLUE, RED, YELLOW, GREEN, GRAY])
        fig.update_traces(textinfo='none', sort=False,
                          hovertemplate='%{label}<br>$%{value:,}<br>%{percent}<extra></extra>')
        style(fig, height=300)
        fig.update_layout(showlegend=True,
                          legend=dict(orientation='h', y=-0.08, x=0.5, xanchor='center'),
                          annotations=[dict(text=f"<b style='font-size:30px'>{top_share:.0%}</b><br>"
                                                 f"<span style='color:{SUBTEXT}'>{top_category}</span>",
                                            showarrow=False, font=dict(size=14))])
        show(fig)
        insight(f"{top_category} earns ~{top_vs_next:.1f}x more than the next category ({result.index[1]}).")

with c2:
    with st.container(key="card_daily"):
        card_title("Daily Revenue", "Nov 2020 – Jan 2021")
        daily = purchase_date.reset_index()
        fig = px.line(daily, x='day', y='price_in_usd', line_shape='spline',
                      labels={'day': '', 'price_in_usd': 'Revenue (USD)'})
        fig.update_traces(line_color=BLUE, line_width=3, fill='tozeroy',
                          fillcolor='rgba(66,133,244,0.10)',
                          hovertemplate='%{x|%b %d}<br>$%{y:,}<extra></extra>')
        fig.add_annotation(x=peak_day, y=purchase_date.max(),
                           text=f"Peak · {peak_day:%b %d}", showarrow=True, arrowhead=0,
                           ay=-28, bgcolor=TEXT, font=dict(color='white', size=12),
                           borderpad=5)
        show(style(fig, height=300))
        insight("Sales peak from mid-Nov to mid-Dec (Cyber Monday is the top day), then drop sharply before Christmas.")

with c3:
    with st.container(key="card_funnel"):
        card_title("Checkout Funnel", "Unique sessions at each step")
        cart = funnel['add_to_cart']
        checkout = funnel['begin_checkout']
        bought = funnel['purchase']

        def fn_row(label, value, pct, color):
            return ('<div class="fn-row">'
                    f'<div class="fn-head"><span>{label}</span><span><b>{value:,}</b> · {pct:.0%}</span></div>'
                    f'<div class="fn-track"><div class="fn-fill" style="width:{pct * 100:.1f}%; background:{color}"></div></div>'
                    '</div>')

        html(f'<div class="fn-big">{conversion_rate:.1%}</div>'
             '<div class="fn-big-sub">of cart sessions end in a purchase</div>'
             + fn_row("Add to cart", cart, 1.0, BLUE)
             + fn_row("Begin checkout", checkout, checkout / cart, YELLOW)
             + fn_row("Purchase", bought, bought / cart, GREEN))
        insight("Biggest drop: cart → checkout. About half of shoppers never start checkout.")

st.write("")

# ===== ROW 3: DEVICE · COUNTRIES · TOP APPAREL =====
c4, c5, c6 = st.columns([1, 1.2, 1.5])

with c4:
    with st.container(key="card_device"):
        card_title("Conversion by Device", "Cart sessions → purchase")
        dev = device_rate.sort_values(ascending=False).reset_index(name='rate')
        fig = px.bar(dev, x='device', y='rate', color='device',
                     labels={'device': '', 'rate': ''},
                     color_discrete_sequence=[BLUE, RED, YELLOW])
        fig.update_traces(texttemplate='%{y:.1%}', textposition='outside', width=0.5,
                          hovertemplate='%{x}<br>%{y:.1%}<extra></extra>')
        fig.update_yaxes(tickformat='.0%', range=[0, 0.4])
        show(style(fig, height=300))
        insight("No meaningful difference across devices (~28–30%).")

with c5:
    with st.container(key="card_country"):
        card_title("Top 10 Countries", "Revenue (USD)")
        ctry = country_revenue.reset_index()
        colors = [BLUE if i == 0 else GRAY for i in range(len(ctry))]
        fig = px.bar(ctry, x='country', y='price_in_usd',
                     labels={'country': '', 'price_in_usd': ''})
        fig.update_traces(marker_color=colors, hovertemplate='%{x}<br>$%{y:,}<extra></extra>')
        fig.update_yaxes(tickprefix='$')
        show(style(fig, height=300))
        insight(f"The {ctry['country'].iloc[0]} earns ~{us_vs_next:.1f}x more than #2 ({ctry['country'].iloc[1]}).")

with c6:
    with st.container(key="card_apparel"):
        card_title("Top 10 Apparel Products", "Revenue (USD)")
        top10 = apparel_result.head(10).sort_values(ascending=True).reset_index()
        top10['short'] = top10['name'].str.replace('Google ', '', regex=False)
        fig = px.bar(top10, x='price_in_usd', y='short', orientation='h',
                     labels={'short': '', 'price_in_usd': ''})
        fig.update_traces(marker_color=GREEN, width=0.6,
                          hovertemplate='%{y}<br>$%{x:,}<extra></extra>')
        fig.update_xaxes(tickprefix='$', showgrid=True, gridcolor='#F1F3F4')
        fig.update_yaxes(showgrid=False)
        show(style(fig, height=300))
        insight("All top 10 are warm tops or outer layers, likely driven by the winter season.")

st.write("")

# ===== ROW 4: PRODUCT ISSUES + RECOMMENDATIONS =====
c7, c8 = st.columns([1.4, 1])

with c7:
    with st.container(key="card_issues"):
        card_title("Product Issues", "Where interest doesn't turn into sales")

        zc = zero_checkout.reset_index()
        zc['purchase_rate'] = zc['purchase_rate'] * 100
        ab = abandoned.reset_index()
        ab['checkout_rate'] = ab['checkout_rate'] * 100

        t1, t2 = st.tabs(["Most abandoned checkouts", "Popular, almost never bought"])
        with t1:
            st.dataframe(
                ab, hide_index=True, width="stretch",
                column_config={
                    'name': 'Product',
                    'add_to_cart': st.column_config.NumberColumn('Carts', format='%d'),
                    'begin_checkout': st.column_config.NumberColumn('Checkouts', format='%d'),
                    'purchase': st.column_config.NumberColumn('Purchases', format='%d'),
                    'abandoned': st.column_config.NumberColumn('Abandoned', format='%d'),
                    'checkout_rate': st.column_config.ProgressColumn(
                        'Checkout → purchase', format='%.1f%%', min_value=0, max_value=100),
                })
            insight("YouTube Twill Sandwich Cap Black: 2,449 checkouts but only 93 purchases (3.8% vs ~20% average).")
        with t2:
            st.dataframe(
                zc, hide_index=True, width="stretch",
                column_config={
                    'name': 'Product',
                    'add_to_cart': st.column_config.NumberColumn('Carts', format='%d'),
                    'begin_checkout': st.column_config.NumberColumn('Checkouts', format='%d'),
                    'purchase': st.column_config.NumberColumn('Purchases', format='%d'),
                    'purchase_rate': st.column_config.ProgressColumn(
                        'Cart → purchase', format='%.2f%%', min_value=0, max_value=5),
                })
            insight("Many popular items have 500+ cart adds but 0 checkouts: possible bug, stock, or tracking issue.")

with c8:
    with st.container(key="card_recs"):
        card_title("Key Recommendations", "In priority order")
        recs = [
            ("Fix possible technical issues",
             "Google Women's Striped L/S had 11,847 cart adds and 0 checkouts. Test product pages and checkout."),
            ("Review the YouTube Twill Cap",
             "3.8% checkout-to-purchase vs ~20% average. Check price, shipping, and stock."),
            ("Reduce cart abandonment",
             "Only ~48% of cart sessions reach checkout, the biggest drop in the funnel."),
            ("Focus on apparel",
             "Especially warm tops and outer layers."),
            ("Prepare for the season",
             "Promote Black Friday / Cyber Monday; stock winter items early."),
            ("Boost late December",
             "Offer free expedited shipping for last-minute gifts."),
            ("Target key markets",
             "US first, then India and Canada."),
        ]
        rec_colors = [RED, YELLOW, BLUE, GREEN, BLUE, RED, GREEN]
        rec_html = ""
        for i, ((title, text), color) in enumerate(zip(recs, rec_colors), start=1):
            rec_html += ('<div class="rec">'
                         f'<div class="rec-num" style="background:{color}">{i}</div>'
                         f'<div><div class="rec-title">{title}</div><div class="rec-text">{text}</div></div>'
                         '</div>')
        html(rec_html)
        with st.expander("Data limitations"):
            st.markdown(
                "- Data covers Nov 2020 – Jan 2021 only; seasonal patterns need year-round data to confirm.\n"
                "- Event tracking is inconsistent: some products show purchases without checkouts, "
                "or more checkouts than add-to-carts."
            )

    st.caption("Independent portfolio project using a public Kaggle dataset. Not affiliated with or endorsed by Google.")
