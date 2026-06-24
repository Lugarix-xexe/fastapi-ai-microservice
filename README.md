# AI Integration Microservice (FastAPI + Docker)

A production-ready, asynchronous Python backend microservice designed for seamless LLM (Large Language Model) integration. Supports both official Cloud APIs and local open-source models.

## 🚀 Key Features

* **Asynchronous Architecture:** Built on top of FastAPI and Uvicorn for high performance.
* **Dual AI Engine:** Dynamically switches between OpenAI (GPT-4o-mini) and local open-source models (Llama 3 via Ollama).
* **Robust Configuration:** Strict environment variables validation using Pydantic Settings.
* **Production-Grade Dockerfile:** Features a secure multi-stage build and non-root execution (`appuser`) for enhanced security.
* **Clean Layered Structure:** Divided into Routing (API), Business Logic (Core), and Schemas.

## 🛠️ Tech Stack

* **Language:** Python 3.12+
* **Framework:** FastAPI
* **Validation:** Pydantic v2
* **Containerization:** Docker / Docker Desktop (WSL 2 supported)
* **LLM Client:** OpenAI SDK (compatible with Ollama API)

## 📁 Project Structure

```text
my_ai_service/
├── src/
│   ├── api/v1/         # Route endpoints and router assembly
│   ├── core/           # Business logic & AI Engine setup
│   ├── config.py       # Pydantic configuration & env reader
│   └── main.py         # Application entry point
├── .env                # Local environment variables
├── requirements.txt    # Python dependencies
└── Dockerfile          # Multi-stage secure build instructions
```

## ⚙️ Quick Start

### 1. Prerequisites
Ensure you have **Docker Desktop** installed and running on your system.

### 2. Setup Environment
Create a `.env` file in the root directory:
```env
API_V1_STR=/api/v1
PROJECT_NAME="AI Integration Service"
OPENAI_API_KEY="" # Leave empty to use local Ollama
OLLAMA_BASE_URL="http://docker.internal"
```

### 3. Build and Run via Docker
Open your terminal and execute the following commands:

```bash
# Build the production Docker image
docker build -t my-ai-app .

# Run the container
docker run -p 8000:8000 my-ai-app
```

### 4. API Documentation
Once the container is running, open your browser and navigate to:
* **Interactive Swagger UI:** `http://127.0.0`

## 🔒 Security & Best Practices
* **Non-Root User:** The container runs under a custom user `appuser` (UID 8888) to prevent root-exploit vulnerabilities.
* **Multi-Stage Build:** Dependencies are isolated in a builder stage, keeping the final runner image clean, small, and fast.
