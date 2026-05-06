# Transaction Analytics Service

An AI-powered backend system for transaction analytics, intelligent reporting, and document-based question answering using RAG (Retrieval-Augmented Generation).

This project combines:

*  FastAPI microservices
*  AI-generated financial insights
*  RAG-based document querying
*  MySQL + FAISS vector database
*  Ollama + Llama3 integration
*  Dockerized architecture

---

#  Features

##  CRUD Transaction APIs

Perform complete transaction management:

* Create transactions
* Fetch records
* Update transactions
* Delete transactions

---

##  AI-Powered Reporting

Generate intelligent financial insights using LLMs:

* Spending summaries
* Category analysis
* Trend explanations
* Failure analysis
* Natural language insights

Powered by:

* Ollama
* Llama3
* Prompt Engineering

---

##  RAG-Based Document Intelligence

Upload documents and ask natural language questions.

Supported formats:

* PDF
* TXT
* CSV

RAG pipeline:

1. Upload document
2. Parse and chunk text
3. Generate embeddings
4. Store in FAISS vector database
5. Retrieve relevant chunks
6. Generate AI answer using LLM

---

#  System Architecture

```text
Client
   ↓
API Service (FastAPI)
   ↓
AI Report Service
   ↓
MySQL + FAISS + Ollama

Worker Service handles:
- document parsing
- chunking
- embedding generation
- background processing
```

---

#  Project Structure

```bash
transaction-ai-service/
│
├── api-service/
│   ├── main.py
│   ├── crud.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── ai_client.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── ai-report-service/
│   ├── main.py
│   ├── service.py
│   ├── database.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── rag/
│       ├── ingestion/
│       ├── embeddings/
│       └── retrieval/
│
├── worker-service/
│   ├── worker.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── shared/
├── infra/
├── docker-compose.yml
└── README.md
```

---

#  Tech Stack

## Backend

* FastAPI
* SQLAlchemy
* Pydantic
* MySQL

## AI & RAG

* Ollama
* Llama3
* LangChain
* FAISS
* HuggingFace Embeddings
* Sentence Transformers

## DevOps

* Docker
* Docker Compose

---

#  API Endpoints

##  Transaction APIs

| Method | Endpoint               |
| ------ | ---------------------- |
| POST   | `/api/v1/records`      |
| GET    | `/api/v1/records`      |
| GET    | `/api/v1/records/{id}` |
| PUT    | `/api/v1/records/{id}` |
| DELETE | `/api/v1/records/{id}` |

---

##  AI Reporting APIs

| Endpoint                                 | Description                   |
| ---------------------------------------- | ----------------------------- |
| `/api/v1/ai-summary/{user_id}`           | AI-generated spending summary |
| `/api/v1/ai-category-insights/{user_id}` | Category insights             |
| `/api/v1/ai-trend/{user_id}`             | Trend analysis                |
| `/api/v1/ai-failures/{user_id}`          | Failure analysis              |

---

## 🔹 RAG APIs

| Endpoint      | Description                           |
| ------------- | ------------------------------------- |
| `/rag/upload` | Upload document                       |
| `/rag/query`  | Ask questions from uploaded documents |

---

#  Docker Setup

## Build Docker Images

```bash
# API Service
docker build -t api-service ./api-service

# AI Report Service
docker build -t ai-report-service ./ai-report-service

# Worker Service
docker build -t worker-service ./worker-service
```

---

## Run Containers

### API Service

```bash
docker run -p 8000:8000 api-service
```

### AI Report Service

```bash
docker run -p 8001:8001 ai-report-service
```

---

#  Run Project Locally

## Start API Service

```bash
cd api-service
uvicorn main:app --reload --port 8000
```

---

## Start AI Report Service

```bash
cd ai-report-service
uvicorn main:app --reload --port 8001
```

---

## Start Ollama

```bash
ollama run llama3
```

---

#  Swagger Documentation

## API Service

```bash
http://localhost:8000/docs
```

## AI Report Service

```bash
http://localhost:8001/docs
```

---

# Validation Implemented

* Amount must be greater than 0
* Status validation (`success` / `failed`)
* Category cannot be empty
* File type validation for RAG uploads

---

# Edge Cases Handled

* Empty datasets
* Invalid file uploads
* No RAG results found
* Validation errors
* Database connection issues
* AI service failure handling

---

#  Key Highlights

* Production-style microservice architecture
* AI-powered financial analytics
* RAG-based document intelligence
* Modular and scalable backend design
* Dockerized services
* Clean API structure with validation and error handling

---

# Future Improvements

* AWS EC2 deployment
* GitHub Actions CI/CD
* Metrics endpoint
* Redis caching
* Queue-based worker system



