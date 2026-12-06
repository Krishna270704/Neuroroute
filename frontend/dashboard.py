
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import time

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="NeuroRoute AI",
    page_icon="🧠",
    layout="wide"
)

# ---------------- HEADER ----------------

st.title("🧠 NeuroRoute")
st.subheader("Self-Optimizing AI Inference Architecture")

st.markdown("""
**Adaptive AI Routing | Complexity Estimation | Confidence Verification | Automatic Escalation**

NeuroRoute dynamically selects an execution path based on query complexity
to balance response quality, latency, and estimated computational cost.
""")

st.divider()

API_URL = "https://neuroroute-api-3bhb.onrender.com/run"

# ---------------- QUERY INPUT ----------------

st.subheader("🔍 AI Query Interface")

query = st.text_area(
    "Enter your query",
    value="Analyze how an adaptive AI inference system can reduce cost and latency while maintaining response quality.",
    height=120
)

run_button = st.button(
    "🚀 Run NeuroRoute",
    type="primary",
    use_container_width=True
)

# ---------------- EXECUTION ----------------

if run_button:

    if not query.strip():
        st.warning("Please enter a query first.")

    else:
        with st.spinner("Analyzing complexity and executing adaptive inference pipeline..."):

            try:
                start_time = time.time()

                response = requests.post(
                    API_URL,
                    json={"query": query},
                    timeout=120
                )

                elapsed_time = round(time.time() - start_time, 2)

                response.raise_for_status()
                result = response.json()

                st.session_state["last_result"] = result

                st.success("Inference completed successfully!")

            except requests.exceptions.RequestException as e:
                st.error(f"API Connection Error: {e}")
                st.stop()

            except ValueError:
                st.error("Invalid JSON response received from API.")
                st.stop()

# ---------------- DISPLAY RESULTS ----------------

if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    complexity_data = result.get("complexity", {})
    confidence_data = result.get("confidence", {})
    route_data = result.get("selected_route", {})
    metrics_data = result.get("metrics", {})

    complexity = complexity_data.get("complexity", "N/A")
    confidence = confidence_data.get("confidence", "N/A")
    latency = result.get("latency_seconds", "N/A")
    escalated = result.get("escalated", False)
    model_used = result.get("model_used", "N/A")
    route_name = route_data.get("route", "N/A")

    st.divider()
    st.header("📊 Inference Results")

    # ---------------- KPI METRICS ----------------

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Complexity",
        complexity
    )

    col2.metric(
        "Confidence",
        confidence
    )

    col3.metric(
        "Latency",
        f"{latency} sec"
    )

    col4.metric(
        "Escalation",
        "Yes" if escalated else "No"
    )

    col5.metric(
        "Selected Model",
        model_used
    )

    # ---------------- ROUTE ----------------

    st.subheader("🛣️ Selected Execution Route")

    st.info(f"NeuroRoute selected: {route_name}")

    st.json(route_data)

    # ---------------- EXECUTION TRACE ----------------

    st.subheader("⚙️ Execution Trace")

    trace = result.get("execution_trace", [])

    if trace:
        for step in trace:
            st.write(f"🔹 {step}")
    else:
        st.write("Execution trace not provided by backend.")

    # ---------------- KNOWLEDGE ----------------

    st.subheader("📚 Retrieved Knowledge")

    context = result.get("retrieved_context")

    if context:
        st.write(context)
    else:
        st.caption("No external knowledge retrieval was used for this query.")

    # ---------------- ANSWER ----------------

    st.subheader("🤖 AI Generated Response")

    st.markdown(result.get("answer", "No answer returned."))

    # ---------------- CONFIDENCE ----------------

    st.subheader("🛡️ Confidence Verification")

    if isinstance(confidence, (int, float)):
        st.progress(max(0.0, min(1.0, float(confidence))))

    st.json(confidence_data)

    if escalated:
        st.warning("Low confidence triggered automatic escalation.")
    else:
        st.success("No escalation was required.")

    # ---------------- METRICS ----------------

    st.subheader("📈 Execution Metrics")

    st.json(metrics_data)

    st.caption(
        "Compute units and token counts may be estimated by the prototype. "
        "They do not represent actual GPU utilization or provider billing."
    )

    # ---------------- RAW RESULT ----------------

    with st.expander("View Complete API Response"):
        st.json(result)

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "NeuroRoute | Adaptive AI Inference | Hackathon Prototype"
)
