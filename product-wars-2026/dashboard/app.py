import sys
from pathlib import Path
import plotly.express as px
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from scoring import WEIGHTS, load, robustness, score

COLORS = ["#2e7bff", "#9b5cff", "#2ee58f", "#8fd3ff"]
st.set_page_config(page_title="Product Wars 2026", layout="wide")
st.title("Product Wars 2026")
st.caption("India, cutoff 25 Dec 2026. Scores are analyst judgments, not lab tests.")

basis = st.sidebar.radio("Price basis", ["price_current", "price_launch"],
                         format_func=lambda x: x.split("_")[1].title())
weights = {k: st.sidebar.slider(f"{k.title()} weight", 0, 50, v) for k, v in WEIGHTS.items()}
names = load("scores").phone.tolist()
picked = st.sidebar.multiselect("Phones", names, names) or names
df = score(weights, basis)
df = df[df.phone.isin(picked)]
cmap = dict(zip(names, COLORS))

def bar(data, x, y, **kw):
    st.plotly_chart(px.bar(data, x=x, y=y, color="phone", color_discrete_map=cmap, **kw))

tabs = st.tabs(["Scores", "Pricing", "Specs", "AI", "Reviews", "SWOT", "Sources"])
with tabs[0]:
    bar(df, "phone", "total", range_y=[0, 100])
    long = df.melt("phone", list(WEIGHTS), "criterion", "score")
    bar(long, "criterion", "score", barmode="group")
    st.dataframe(df[["phone", "total", "confidence", "basis"]], hide_index=True)
    st.subheader("Wins across 5,000 random weightings of all four phones (%)")
    st.dataframe(robustness(basis))
with tabs[1]:
    bar(df, "phone", basis, labels={basis: "INR (base variant)"})
    st.warning("vivo's base is 512 GB, others are 256 GB. Galaxy current price is conflicting.")
with tabs[2]:
    f = load("facts")
    f["value"] = f.value.astype(str)
    st.dataframe(f, hide_index=True)
with tabs[3]:
    st.dataframe(load("ai_features"), hide_index=True)
with tabs[4]:
    r = load("review_signals")
    r = r[r.phone.isin(picked)]
    st.info("Selected expert-review findings, not a representative sample. Customer sentiment: not available.")
    st.dataframe(r, hide_index=True)
with tabs[5]:
    s = load("swot")
    phone = st.selectbox("Phone", picked)
    st.table(s[s.phone == phone][["quadrant", "point"]].set_index("quadrant"))
with tabs[6]:
    st.dataframe(load("sources"), hide_index=True, column_config={"url": st.column_config.LinkColumn()})
