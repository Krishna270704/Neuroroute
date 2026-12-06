
# 🚀 NeuroRoute
### Self-Optimizing AI Inference Architecture

<p align="center">
  <b>Smarter Routing • Adaptive Intelligence • Efficient AI</b>
</p>

<p align="center">
  <a href="https://neuroroute-nqpatbqn9lzp7etffnheaz.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Launch_NeuroRoute-FF4B4B?style=for-the-badge" alt="Live Demo"/>
  </a>
  <a href="https://neuroroute-api-3bhb.onrender.com/docs">
    <img src="https://img.shields.io/badge/API-Swagger_Docs-009688?style=for-the-badge&logo=swagger&logoColor=white" alt="Swagger API"/>
  </a>
  <a href="https://neuroroute-api-3bhb.onrender.com/health">
    <img src="https://img.shields.io/badge/Backend-Health_Check-4CAF50?style=for-the-badge" alt="Backend Health"/>
  </a>
</p>

---

## 🧠 Overview

**NeuroRoute** is an adaptive AI inference architecture that dynamically selects an execution path based on query complexity, evaluates response confidence, and escalates low-confidence responses to a more advanced reasoning model.

Instead of processing every query through the same expensive model, NeuroRoute attempts to balance response quality, computational efficiency, and latency through intelligent inference routing.

The project demonstrates how adaptive model selection, knowledge retrieval, confidence verification, and automatic escalation can contribute to more efficient AI inference systems.

## ✨ Key Features

- **Dynamic Complexity Estimation** — Classifies incoming queries as LOW, MEDIUM, or HIGH complexity.
- **Intelligent Inference Routing** — Selects an execution path based on estimated query complexity.
- **Multi-Path Architecture** — Supports Fast, Knowledge, and Reasoning inference paths.
- **Knowledge Retrieval** — Retrieves relevant information to provide additional context for medium-complexity queries.
- **Confidence Verification** — Evaluates generated responses using heuristic confidence signals.
- **Automatic Escalation** — Retries low-confidence responses using a more advanced model.
- **Execution Trace** — Displays routing decisions and inference workflow.
- **Performance Metrics** — Tracks estimated compute units, token usage, confidence, escalation, and latency.
- **Interactive Dashboard** — Visualizes inference results and system metrics using Streamlit.
- **REST API** — Exposes inference functionality through FastAPI.

## 🔴 Problem Statement

Traditional AI inference pipelines often use a fixed model or execution strategy for every query.

This creates several challenges:

- Unnecessary computation for simple queries
- Increased inference latency
- Higher API usage and potential cost
- Limited adaptability to query complexity
- Lack of automated confidence-based escalation

NeuroRoute addresses these challenges by dynamically selecting inference strategies and supporting automatic escalation when confidence is insufficient.

## 💡 Proposed Solution

NeuroRoute analyzes incoming queries and assigns an estimated complexity level.

Based on the estimated complexity, it selects one of three inference paths:

| Complexity | Execution Path | Model Strategy |
|---|---|---|
| LOW | FAST_PATH | Fast inference using GPT-OSS 20B configuration |
| MEDIUM | KNOWLEDGE_PATH | Keyword retrieval + contextual GPT-OSS 20B inference |
| HIGH | REASONING_PATH | Advanced inference using GPT-OSS 120B configuration |

After inference, the Confidence Verifier evaluates the generated response.

If the confidence score falls below the configured threshold, the system automatically escalates the query to an advanced reasoning model for another attempt.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User Query"] --> B["Complexity Estimator"]
    B --> C{"Complexity Level"}

    C -->|"LOW"| D["FAST_PATH"]
    C -->|"MEDIUM"| E["KNOWLEDGE_PATH"]
    C -->|"HIGH"| F["REASONING_PATH"]

    D --> G["Fast LLM - GPT-OSS 20B"]
    E --> H["Keyword Knowledge Retrieval"]
    H --> I["Context-Aware LLM - GPT-OSS 20B"]
    F --> J["Advanced LLM - GPT-OSS 120B"]

    G --> K["Confidence Verifier"]
    I --> K
    J --> K

    K --> L{"Confidence Threshold Passed?"}

    L -->|"YES"| M["Final Answer"]
    L -->|"NO"| N["Automatic Escalation"]

    N --> O["Advanced Reasoning Retry"]
    O --> P["Post-Escalation Verification"]
    P --> M

    M --> Q["Metrics Tracker"]
    Q --> R["FastAPI Backend"]
    R --> S["Streamlit Dashboard"]
```

## ⚙️ Core Components

### 1. Complexity Estimator
Analyzes query characteristics such as query length and complexity-related keywords.

**Output:**
- Complexity level
- Complexity score
- Word count

### 2. Dynamic Router
Selects the appropriate inference path based on estimated query complexity.

- `FAST_PATH` — Simple queries
- `KNOWLEDGE_PATH` — Medium-complexity queries
- `REASONING_PATH` — High-complexity queries

### 3. Model Registry
Maps complexity levels to available LLM configurations.

The prototype uses Groq-hosted OpenAI-compatible model configurations.

### 4. Knowledge Retrieval
Retrieves relevant information from a small knowledge collection and provides additional context to the LLM.

The current implementation uses keyword-overlap retrieval rather than semantic embedding-based RAG.

### 5. Inference Engine
Handles model requests, prompt construction, context integration, and LLM response generation.

### 6. Confidence Verifier
Evaluates response confidence using heuristic signals such as answer characteristics, uncertainty indicators, and query coverage.

If confidence is insufficient, the system can trigger escalation.

> Confidence scores are heuristic indicators and are not calibrated probabilities of factual correctness.

### 7. Automatic Escalation
Retries low-confidence responses using the advanced reasoning model and performs post-escalation verification.

### 8. Metrics Tracker
Tracks performance indicators including:

- Estimated input tokens
- Estimated output tokens
- Total estimated tokens
- Estimated compute units
- Escalation status
- Response latency

> Compute units are prototype estimates and do not represent actual GPU utilization or provider billing.

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI Provider | Groq API |
| Model Configurations | GPT-OSS 20B / GPT-OSS 120B |
| Frontend Dashboard | Streamlit |
| API Documentation | Swagger UI |
| HTTP Client | Requests |
| Configuration | python-dotenv |
| Data Visualization | Plotly |
| Development Environment | VS Code |
| Version Control | Git & GitHub |
| Deployment | Render & Streamlit Community Cloud |

## 📂 Project Structure

```text
neuroroute/
│
├── backend/
│   ├── main.py
│   ├── router.py
│   ├── complexity.py
│   ├── engine.py
│   ├── verifier.py
│   ├── metrics.py
│   ├── knowledge.py
│   └── model_registry.py
│
├── frontend/
│   └── dashboard.py
│
├── tests/
│   ├── benchmark.py
│   ├── test_neuroroute.py
│   └── visualize.py
│
├── .env
├── requirements.txt
├── .gitignore
└── README.md
```

## 🌐 Live Deployment

| Component | Platform | Link |
|---|---|---|
| Interactive Dashboard | Streamlit Cloud | [Launch Dashboard](https://neuroroute-nqpatbqn9lzp7etffnheaz.streamlit.app/) |
| Backend API | Render | [Open API](https://neuroroute-api-3bhb.onrender.com) |
| API Documentation | FastAPI / Swagger | [Explore API](https://neuroroute-api-3bhb.onrender.com/docs) |
| Health Check | FastAPI | [Check Health](https://neuroroute-api-3bhb.onrender.com/health) |

## 🚀 Local Installation

### Prerequisites

- Python 3.10 or compatible version
- Git
- Groq API key
- VS Code (recommended)

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd neuroroute
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your GitHub repository URL.

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Add any other environment variables required by your project configuration.

**Never commit API keys or secrets to GitHub.**

### 5. Start the FastAPI Backend

```powershell
uvicorn backend.main:app --reload
```

Backend:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit Dashboard

Open another terminal:

```powershell
streamlit run frontend/dashboard.py
```

Dashboard:

http://localhost:8501

Ensure the dashboard API configuration points to your local backend when running locally.

## 🔌 API Usage

### Endpoint

```http
POST /run
```

### Request

```json
{
  "query": "Explain how adaptive AI inference works.",
  "test_force_escalation": false
}
```

### API Response

The API provides information such as:

- Estimated complexity
- Selected execution route
- Model used
- Execution trace
- Retrieved knowledge context
- Generated answer
- Confidence assessment
- Escalation status
- Estimated performance metrics
- Response latency

### Interactive API Testing

Test the deployed API directly using Swagger:

[Open NeuroRoute Swagger](https://neuroroute-api-3bhb.onrender.com/docs)

## 🧪 Testing & Validation

### Run System Tests

```powershell
python tests/test_neuroroute.py
```

### Run Benchmark

```powershell
python tests/benchmark.py
```

### Run Benchmark Visualization

```powershell
streamlit run tests/visualize.py
```

### System Validation Results

| Test | Result |
|---|---|
| API Health Check | PASS |
| FAST_PATH Routing | PASS |
| KNOWLEDGE_PATH Routing | PASS |
| REASONING_PATH Routing | PASS |
| Forced Confidence Escalation | PASS |
| Advanced Model Retry | PASS |
| Post-Escalation Verification | PASS |

**Overall System Test Results: 4/4 PASS**

Forced escalation testing validates the escalation workflow but does not independently establish the accuracy of real-world confidence detection.

## 📊 Preliminary Benchmark Results

The prototype was evaluated against a fixed HIGH-complexity inference baseline.

| Metric | Adaptive Routing | Fixed HIGH |
|---|---:|---:|
| Average Estimated Compute Units | 2.40 | 4.00 |
| Average Observed Latency | 1.527 sec | 1.937 sec |

### Observed Results

- Estimated compute-unit reduction: **40%**
- Observed average latency reduction: **21.15%**
- Successful adaptive queries: **10/10**
- Escalations during benchmark: **0**

### Benchmark Interpretation

These results are based on a preliminary single-run benchmark of ten queries.

They are not statistically validated production results.

Observed latency may vary due to model selection, network conditions, provider load, and API behavior.

Estimated compute units are internal prototype metrics and do not represent actual GPU resource usage or guaranteed API billing savings.

## 🔮 Future Enhancements

- Machine-learning-based complexity prediction
- Semantic embeddings and vector database integration
- Calibrated confidence estimation
- Grounded answer verification
- Improved latency and token-cost tracking
- Multi-model and multi-tool execution graph
- Adaptive routing based on historical performance
- Controlled benchmark datasets and statistical evaluation
- Real-time monitoring and analytics dashboard

## 🎯 Project Objective

NeuroRoute aims to demonstrate that intelligent inference routing can help balance response quality, computational efficiency, and latency by dynamically selecting execution strategies instead of applying a fixed pipeline to every query.

## 👨‍💻 Author

**Krishna**

B.Tech — Artificial Intelligence & Machine Learning

JIMS Engineering Management and Technical Campus

---

<p align="center">
  <b>NeuroRoute — Smarter Routing. Adaptive Intelligence. Efficient AI.</b>
</p>
