
import requests
import json
import time

API_URL = "http://127.0.0.1:8000"
RUN_URL = f"{API_URL}/run"

TEST_CASES = [
    {
        "name": "LOW Complexity - Fast Path",
        "query": "What is Python?",
        "expected_route": "FAST_PATH",
        "force_escalation": False,
        "expected_escalation": False
    },
    {
        "name": "MEDIUM Complexity - Knowledge Path",
        "query": "Explain how RAG works in AI.",
        "expected_route": "KNOWLEDGE_PATH",
        "force_escalation": False,
        "expected_escalation": False
    },
    {
        "name": "HIGH Complexity - Reasoning Path",
        "query": "Analyze and design a scalable AI inference architecture with optimization strategies.",
        "expected_route": "REASONING_PATH",
        "force_escalation": False,
        "expected_escalation": False
    },
    {
        "name": "Forced Confidence Escalation",
        "query": "What is Python?",
        "expected_route": "REASONING_PATH",
        "force_escalation": True,
        "expected_escalation": True
    }
]


def check_health():
    print("\nChecking API health...")

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=10
        )

        response.raise_for_status()

        print("API Health: PASS")
        return True

    except requests.RequestException as e:
        print(f"API Health: FAIL - {e}")
        return False


def run_test(test_case):

    print("\n" + "=" * 60)
    print(f"TEST: {test_case['name']}")
    print("=" * 60)

    payload = {
        "query": test_case["query"],
        "test_force_escalation": test_case["force_escalation"]
    }

    try:
        start_time = time.perf_counter()

        response = requests.post(
            RUN_URL,
            json=payload,
            timeout=180
        )

        elapsed = round(
            time.perf_counter() - start_time,
            2
        )

        if response.status_code != 200:
            print(f"API ERROR: HTTP {response.status_code}")
            print(response.text[:500])
            return False

        result = response.json()

        required_fields = [
            "answer",
            "complexity",
            "selected_route",
            "model_used",
            "execution_trace",
            "confidence",
            "escalated",
            "metrics",
            "latency_seconds"
        ]

        for field in required_fields:
            if field not in result:
                print(f"Missing field: {field}")
                return False

        route = result["selected_route"].get("path")
        escalated = result["escalated"]
        confidence = result["confidence"].get("confidence")

        print(f"Complexity: {result['complexity']['complexity']}")
        print(f"Route: {route}")
        print(f"Model: {result['model_used']}")
        print(f"Confidence: {confidence}")
        print(f"Escalated: {escalated}")
        print(f"Latency: {elapsed}s")

        print("\nExecution Trace:")

        for step in result["execution_trace"]:
            print(f"  -> {step}")

        print("\nMetrics:")
        print(json.dumps(result["metrics"], indent=2))

        route_pass = (
            route == test_case["expected_route"]
        )

        escalation_pass = (
            escalated == test_case["expected_escalation"]
        )

        answer_pass = (
            isinstance(result["answer"], str)
            and len(result["answer"].strip()) >= 20
        )

        if route_pass and escalation_pass and answer_pass:
            print("\nTEST RESULT: PASS")
            return True

        print("\nTEST RESULT: FAIL")

        if not route_pass:
            print(
                f"Expected route: {test_case['expected_route']}"
            )

        if not escalation_pass:
            print(
                f"Expected escalation: "
                f"{test_case['expected_escalation']}"
            )

        if not answer_pass:
            print("Answer validation failed.")

        return False

    except requests.RequestException as e:
        print(f"Request failed: {e}")
        return False

    except (KeyError, ValueError, TypeError) as e:
        print(f"Response validation failed: {e}")
        return False


def main():

    print("=" * 60)
    print("        NEUROROUTE SYSTEM VALIDATION")
    print("=" * 60)

    if not check_health():
        print("\nStart FastAPI before running these tests.")
        return

    passed = 0
    failed = 0

    for test_case in TEST_CASES:

        success = run_test(test_case)

        if success:
            passed += 1
        else:
            failed += 1

        # Avoid immediate back-to-back requests
        time.sleep(5)

    print("\n" + "=" * 60)
    print("             FINAL TEST SUMMARY")
    print("=" * 60)

    print(f"Total Tests: {len(TEST_CASES)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSome tests failed. Review the logs above.")


if __name__ == "__main__":
    main()
