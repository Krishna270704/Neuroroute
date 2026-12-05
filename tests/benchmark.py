
import sys
import os
import time
import re
import requests
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from backend.engine import AIEngine

API_URL = "http://127.0.0.1:8000/run"
OUTPUT_FILE = os.path.join(PROJECT_ROOT, "benchmark_results.csv")

TEST_QUERIES = [
    "What is Python?",
    "Define machine learning.",
    "Explain neural networks.",
    "Compare CNN and RNN architectures.",
    "Explain how RAG works in AI.",
    "Analyze an enterprise AI architecture.",
    "Design a scalable AI inference pipeline.",
    "How can AI reduce computational cost?",
    "Debug a complex machine learning pipeline.",
    "Optimize an AI system for accuracy and latency."
]

FIXED_COMPUTE = 4
MAX_RETRIES = 3
REQUEST_TIMEOUT = 180

engine = AIEngine()
results = []
failures = []


def post_with_retry(query):
    """Call NeuroRoute API and retry on rate limits."""

    for attempt in range(MAX_RETRIES + 1):

        response = requests.post(
            API_URL,
            json={"query": query},
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 200:
            return response

        if response.status_code == 429 or (
            response.status_code == 502
            and "429" in response.text
        ):

            wait_seconds = 15

            match = re.search(
                r"try again in ([0-9.]+)s",
                response.text,
                re.IGNORECASE
            )

            if match:
                wait_seconds = float(match.group(1)) + 2

            if attempt < MAX_RETRIES:
                print(
                    f"  Rate limit encountered. "
                    f"Waiting {wait_seconds:.1f}s before retry..."
                )

                time.sleep(wait_seconds)
                continue

        raise RuntimeError(
            f"API HTTP {response.status_code}: "
            f"{response.text[:500]}"
        )

    raise RuntimeError("Maximum retry attempts exceeded")


def validate_response(response):

    data = response.json()

    required = [
        "answer",
        "selected_route",
        "metrics",
        "escalated"
    ]

    for field in required:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    if len(str(data["answer"]).strip()) < 20:
        raise ValueError("Answer too short")

    if "compute_units_estimated" not in data["metrics"]:
        raise ValueError("Missing compute metric")

    if "path" not in data["selected_route"]:
        raise ValueError("Missing route path")

    return data


print("=" * 60)
print("       NEUROROUTE PERFORMANCE BENCHMARK")
print("=" * 60)

print(f"Queries: {len(TEST_QUERIES)}")
print("Adaptive: Dynamic NeuroRoute")
print("Fixed: Always HIGH")
print("Rate-limit retries: Enabled\n")


for i, query in enumerate(TEST_QUERIES, 1):

    print(f"[{i}/{len(TEST_QUERIES)}] {query}")

    try:

        # Adaptive execution
        start = time.perf_counter()

        response = post_with_retry(query)

        adaptive_latency = round(
            time.perf_counter() - start,
            3
        )

        adaptive = validate_response(response)

        adaptive_compute = float(
            adaptive["metrics"]["compute_units_estimated"]
        )

        adaptive_tokens = float(
            adaptive["metrics"]["total_tokens_estimated"]
        )

        adaptive_route = adaptive["selected_route"]["path"]

        adaptive_escalated = bool(
            adaptive["escalated"]
        )

        # Fixed HIGH execution
        start = time.perf_counter()

        fixed_answer = engine.generate(
            query,
            "HIGH"
        )

        fixed_latency = round(
            time.perf_counter() - start,
            3
        )

        if len(str(fixed_answer).strip()) < 20:
            raise ValueError("Fixed answer too short")

        results.append({
            "query": query,
            "adaptive_route": adaptive_route,
            "adaptive_latency_sec": adaptive_latency,
            "adaptive_compute_estimated": adaptive_compute,
            "adaptive_tokens_estimated": adaptive_tokens,
            "adaptive_escalated": adaptive_escalated,
            "fixed_latency_sec": fixed_latency,
            "fixed_compute_estimated": FIXED_COMPUTE
        })

        print(
            f"  Adaptive: {adaptive_latency}s | "
            f"{adaptive_route} | "
            f"Compute: {adaptive_compute}"
        )

        print(
            f"  Fixed HIGH: {fixed_latency}s | "
            f"Compute: {FIXED_COMPUTE}"
        )

        print("  SUCCESS\n")

        # Avoid sending requests back-to-back
        time.sleep(5)

    except Exception as e:

        failures.append({
            "query": query,
            "error": str(e)
        })

        print(f"  FAILED: {e}\n")


if results:

    df = pd.DataFrame(results)

    df.to_csv(OUTPUT_FILE, index=False)

    adaptive_compute = df[
        "adaptive_compute_estimated"
    ].mean()

    fixed_compute = df[
        "fixed_compute_estimated"
    ].mean()

    adaptive_latency = df[
        "adaptive_latency_sec"
    ].mean()

    fixed_latency = df[
        "fixed_latency_sec"
    ].mean()

    compute_reduction = (
        1 - adaptive_compute / fixed_compute
    ) * 100

    latency_reduction = (
        1 - adaptive_latency / fixed_latency
    ) * 100

    print("\n" + "=" * 60)
    print("                 RESULTS")
    print("=" * 60)

    print(f"Successful queries: {len(results)}/{len(TEST_QUERIES)}")
    print(f"Failed queries: {len(failures)}")

    print(f"\nAdaptive average compute: {adaptive_compute:.2f}")
    print(f"Fixed HIGH average compute: {fixed_compute:.2f}")
    print(f"Estimated compute reduction: {compute_reduction:.2f}%")

    print(f"\nAdaptive average latency: {adaptive_latency:.3f}s")
    print(f"Fixed HIGH average latency: {fixed_latency:.3f}s")
    print(f"Observed latency reduction: {latency_reduction:.2f}%")

    print("\nEscalations:", int(df["adaptive_escalated"].sum()))

    print("\nRoute Distribution:")
    print(df["adaptive_route"].value_counts())

    print(f"\nCSV saved at: {OUTPUT_FILE}")

else:
    print("No successful results collected.")

if failures:

    print("\nFailed Queries:")

    for item in failures:
        print(f"\n{item['query']}")
        print(item["error"])

print("\nBenchmark completed.")
print(
    "Compute values are estimates, not actual GPU utilization "
    "or provider billing. Latency is subject to API/network variation."
)
