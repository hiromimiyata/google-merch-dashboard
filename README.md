# Google Merchandise Store: Revenue Analysis

E-commerce analysis dashboard built with Python, Streamlit, and Plotly.
**Question:** How can the Google Merchandise Store increase revenue?

🔗 **[Live dashboard](https://satellite-studio-merch.streamlit.app/)**

![Dashboard screenshot](dashboard1.png)
![Dashboard screenshot](dashboard2.png)

## Key Findings & Recommendations

1. **Fix possible technical issues:** Several popular products had high cart adds but 0 checkouts (e.g. Google Women's Striped L/S: 11,847 cart adds, 0 checkouts). Test product pages and the checkout flow.
2. **Review the YouTube Twill Cap:** 2,449 checkouts but only 93 purchases (3.8% vs. ~20% store average). Check price, shipping, and stock.
3. **Reduce cart abandonment:** Only ~48% of cart sessions reach checkout, the biggest drop in the funnel.
4. **Focus on apparel:** Apparel earns ~8.5x more revenue than the next category; all top 10 apparel products are warm tops or outer layers.
5. **Prepare for the season:** Revenue peaks mid-November to mid-December, with Cyber Monday as the top day.
6. **Boost late December:** Sales drop sharply before Christmas; free expedited shipping could capture last-minute buyers.
7. **Target key markets:** The US earns ~4.8x more than India (#2), followed by Canada.

## Data

- **Source:** [Google Merchandise Sales Data (Kaggle)](https://www.kaggle.com/datasets/mexwell/google-merchandise-sales-data)
- **Period:** November 1, 2020 – January 31, 2021
- **Size:**
  - 758,884 events (add to cart, begin checkout, purchase)
  - 1,381 products across 21 categories
  - 270,154 users
  - 15,555 items purchased

## Tools

Python, pandas, Plotly, Streamlit

## Process

1. **Cleaning:** merged events, products, and users; handled missing values; converted dates.
2. **Analysis:** revenue by category, product, time, country, and device; session-level funnel; product drop-off. See the [analysis notebook](portolio1.ipynb).
3. **Dashboard:** built and deployed with Streamlit Community Cloud.

## Limitations

- Data covers 3 winter months only; seasonal patterns need year-round data to confirm.
- Event tracking is inconsistent (e.g. some purchases without checkouts).

## Credit

Analysis by Hiromi Miyata (Satellite Studio). Dashboard layout built with AI assistance.
Independent portfolio project, not affiliated with or endorsed by Google.