
import pandas as pd
import plotly.express as px
import streamlit as st
import os

CSV_PATH = "benchmark_results.csv"

st.set_page_config(
    page_title="NeuroRoute Benchmark",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 NeuroRoute Performance Benchmark")
st.caption("Adaptive AI Inference vs Fixed High-Compute Pipeline")

if not os.path.exists(CSV_PATH):
    st.error("benchmark_results.csv not found. Run benchmark.py first.")
    st.stop()

df = pd.read_csv(CSV_PATH)

col1, col2, col3 = st.columns(3)

adaptive_compute = df["adaptive_compute"].mean()
fixed_compute = df["fixed_compute"].mean()

compute_reduction = (
    (1 - adaptive_compute / fixed_compute) * 100
)

adaptive_latency = df["adaptive_latency"].mean()
fixed_latency = df["fixed_latency"].mean()

latency_reduction = (
    (1 - adaptive_latency / fixed_latency) * 100
)

col1.metric(
    "Estimated Compute Reduction",
    f"{compute_reduction:.1f}%"
)

col2.metric(
    "Adaptive Average Latency",
    f"{adaptive_latency:.3f} sec"
)

col3.metric(
    "Latency Improvement",
    f"{latency_reduction:.1f}%"
)

st.divider()

st.subheader("Compute Units Comparison")

compute_df = pd.DataFrame({
    "Pipeline": ["NeuroRoute Adaptive", "Fixed Pipeline"],
    "Compute Units": [adaptive_compute, fixed_compute]
})

fig1 = px.bar(
    compute_df,
    x="Pipeline",
    y="Compute Units",
    color="Pipeline",
    title="Average Estimated Compute Usage"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("Latency Comparison")

latency_df = pd.DataFrame({
    "Pipeline": ["NeuroRoute Adaptive", "Fixed Pipeline"],
    "Latency": [adaptive_latency, fixed_latency]
})

fig2 = px.bar(
    latency_df,
    x="Pipeline",
    y="Latency",
    color="Pipeline",
    title="Average Response Latency"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Query-wise Latency")

fig3 = px.bar(
    df,
    x="query",
    y=["adaptive_latency", "fixed_latency"],
    barmode="group",
    title="Adaptive vs Fixed Latency per Query"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Adaptive Routing Distribution")

route_counts = df["adaptive_route"].value_counts().reset_index()
route_counts.columns = ["Route", "Queries"]

fig4 = px.pie(
    route_counts,
    names="Route",
    values="Queries",
    title="How NeuroRoute Distributes Queries"
)

st.plotly_chart(fig4, use_container_width=True)

st.subheader("Benchmark Data")

st.dataframe(df, use_container_width=True)

st.download_button(
    "Download Benchmark CSV",
    df.to_csv(index=False),
    "neuroroute_benchmark.csv",
    "text/csv"
)

st.caption(
    "Prototype benchmark. Compute units are estimates, "
    "not actual GPU usage or API billing. Validate response "
    "quality and API errors before making performance claims."
)
