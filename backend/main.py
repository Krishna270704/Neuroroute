
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.complexity import ComplexityEstimator
from backend.router import NeuroRouter
from backend.engine import AIEngine
from backend.verifier import ConfidenceChecker
from backend.metrics import MetricsTracker
from backend.knowledge import KnowledgeRetriever
from backend.model_registry import ModelRegistry


# =========================================================
# APPLICATION CONFIGURATION
# =========================================================

app = FastAPI(
    title="NeuroRoute Adaptive AI",
    description=(
        "Self-Optimizing AI Inference Architecture "
        "with Dynamic Routing, Confidence Verification "
        "and Automatic Escalation"
    ),
    version="2.1"
)


# =========================================================
# INITIALIZE COMPONENTS
# =========================================================

estimator = ComplexityEstimator()
router = NeuroRouter()
engine = AIEngine()
verifier = ConfidenceChecker()
metrics_tracker = MetricsTracker()
knowledge = KnowledgeRetriever()
model_registry = ModelRegistry()


# =========================================================
# REQUEST MODEL
# =========================================================

class QueryRequest(BaseModel):

    query: str = Field(
        min_length=2,
        max_length=5000,
        description="Input query for NeuroRoute"
    )

    test_force_escalation: bool = Field(
        default=False,
        description=(
            "Testing flag that forces initial low confidence "
            "to validate escalation. Use false for normal operation."
        )
    )


# =========================================================
# HOME ENDPOINT
# =========================================================

@app.get("/")
def home():

    return {
        "project": "NeuroRoute",
        "version": "2.1",
        "status": "Online",
        "message": "Adaptive AI Inference Engine Ready",

        "pipeline": [
            "Input Query",
            "Complexity Estimation",
            "Dynamic Routing",
            "Model Selection",
            "Knowledge Retrieval",
            "AI Inference",
            "Confidence Verification",
            "Automatic Escalation",
            "Metrics Tracking",
            "Final Response"
        ],

        "components": [
            "Complexity Estimator",
            "Dynamic Router",
            "Model Registry",
            "Knowledge Retrieval",
            "AI Engine",
            "Confidence Checker",
            "Escalation Engine",
            "Metrics Tracker"
        ]
    }


# =========================================================
# HEALTH ENDPOINT
# =========================================================

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "NeuroRoute API",
        "version": "2.1"
    }


# =========================================================
# MAIN INFERENCE ENDPOINT
# =========================================================

@app.post("/run")
def run_neuroroute(request: QueryRequest):

    start_time = time.perf_counter()

    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty."
        )

    execution_trace = []

    retrieved_context = []

    escalated = False

    initial_complexity = None

    selected_model = None

    model_description = None

    # =====================================================
    # STEP 1: COMPLEXITY ESTIMATION
    # =====================================================

    execution_trace.append(
        "Input Query Received"
    )

    analysis = estimator.estimate(query)

    complexity = analysis["complexity"]

    initial_complexity = complexity

    execution_trace.append(
        f"Complexity Estimated: {complexity}"
    )

    # =====================================================
    # STEP 2: DYNAMIC ROUTING
    # =====================================================

    route = router.route(complexity)

    execution_trace.append(
        f"Dynamic Route Selected: {route.get('path', complexity)}"
    )

    # =====================================================
    # STEP 3: MODEL SELECTION
    # =====================================================

    model_config = model_registry.get_model(complexity)

    selected_model = model_config["model_id"]

    model_description = model_config.get(
        "description",
        "Selected inference model"
    )

    execution_trace.append(
        f"Model Selected: {selected_model}"
    )

    # =====================================================
    # STEP 4: EXECUTE INFERENCE PIPELINE
    # =====================================================

    try:

        # -------------------------------------------------
        # LOW COMPLEXITY: FAST PATH
        # -------------------------------------------------

        if complexity == "LOW":

            execution_trace.append(
                "FAST_PATH: Direct LLM Inference"
            )

            answer = engine.generate(
                query=query,
                complexity="LOW",
                model_override=selected_model
            )

        # -------------------------------------------------
        # MEDIUM COMPLEXITY: KNOWLEDGE PATH
        # -------------------------------------------------

        elif complexity == "MEDIUM":

            execution_trace.append(
                "KNOWLEDGE_PATH: Knowledge Retrieval"
            )

            retrieved_context = knowledge.retrieve(
                query,
                top_k=2
            )

            execution_trace.append(
                "KNOWLEDGE_PATH: Context-Aware LLM Inference"
            )

            answer = engine.generate(
                query=query,
                complexity="MEDIUM",
                context=retrieved_context,
                model_override=selected_model
            )

        # -------------------------------------------------
        # HIGH COMPLEXITY: REASONING PATH
        # -------------------------------------------------

        else:

            execution_trace.append(
                "REASONING_PATH: Advanced LLM Inference"
            )

            answer = engine.generate(
                query=query,
                complexity="HIGH",
                model_override=selected_model
            )

        # =================================================
        # STEP 5: CONFIDENCE VERIFICATION
        # =================================================

        execution_trace.append(
            "Confidence Verification"
        )

        confidence_result = verifier.evaluate(
            query=query,
            answer=answer,
            force_low_confidence=request.test_force_escalation
        )

        execution_trace.append(
            "Confidence Score: "
            + str(confidence_result["confidence"])
        )

        # =================================================
        # STEP 6: AUTOMATIC ESCALATION
        # =================================================

        if confidence_result["needs_escalation"]:

            escalated = True

            execution_trace.append(
                "Low Confidence Detected"
            )

            execution_trace.append(
                "Automatic Escalation Triggered"
            )

            advanced_config = model_registry.get_model("HIGH")

            selected_model = advanced_config["model_id"]

            model_description = advanced_config.get(
                "description",
                "Advanced reasoning model after escalation"
            )

            advanced_query = (
                "Re-evaluate the problem carefully. "
                "Check the previous answer for errors, "
                "missing information, and unsupported claims. "
                "Provide a more complete and accurate answer.\n\n"
                "Original query:\n"
                + query
                + "\n\nPrevious answer:\n"
                + answer
            )

            execution_trace.append(
                "Advanced Reasoning Model Retry"
            )

            answer = engine.generate(
                query=advanced_query,
                complexity="HIGH",
                model_override=selected_model
            )

            execution_trace.append(
                "Post-Escalation Confidence Verification"
            )

            confidence_result = verifier.evaluate(
                query=query,
                answer=answer
            )

            route = router.route("HIGH")

            execution_trace.append(
                "Escalation Completed"
            )

            execution_trace.append(
                "Final Confidence Score: "
                + str(confidence_result["confidence"])
            )

        else:

            execution_trace.append(
                "Confidence Threshold Passed"
            )

            execution_trace.append(
                "No Escalation Required"
            )

        # =================================================
        # STEP 7: METRICS TRACKING
        # =================================================

        execution_trace.append(
            "Execution Metrics Calculated"
        )

        metrics = metrics_tracker.calculate(
            query,
            answer,
            complexity,
            escalated
        )

        latency = round(
            time.perf_counter() - start_time,
            3
        )

        # =================================================
        # STEP 8: FINAL RESPONSE
        # =================================================

        execution_trace.append(
            "Final Response Generated"
        )

        return {

            "project": "NeuroRoute",

            "version": "2.1",

            "query": query,

            "complexity": analysis,

            "initial_complexity": initial_complexity,

            "selected_route": route,

            "model_used": selected_model,

            "model_description": model_description,

            "execution_trace": execution_trace,

            "retrieved_context": retrieved_context,

            "answer": answer,

            "confidence": confidence_result,

            "escalated": escalated,

            "metrics": metrics,

            "latency_seconds": latency,

            "status": "success"
        }

    except RuntimeError as e:

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"NeuroRoute internal error: {str(e)}"
        )


# =========================================================
# APPLICATION ENTRY POINT
# =========================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
