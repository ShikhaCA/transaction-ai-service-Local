from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
    BackgroundTasks
)

import shutil
import time
import logging
import ollama

client = ollama.Client(
    host="http://host.docker.internal:11434"
)

from service import (
    get_transactions,
    generate_summary,
    generate_category_insights,
    generate_trend_analysis,
    generate_failure_analysis
)

from rag.ingestion.loader import load_pdf
from rag.ingestion.chunker import split_documents

from rag.embeddings.vector_store import (
    store_embeddings,
    list_documents,
    delete_document
)

from rag.retrieval.retriever import retrieve_docs


# ================================
# LOGGER
# ================================
logger = logging.getLogger(__name__)


# ================================
# FASTAPI APP
# ================================
app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "AI Report Service Running 🚀"
    }


# ================================
# BACKGROUND DOCUMENT PROCESSING
# ================================
def process_document(file_path):

    start_time = time.time()

    docs = load_pdf(file_path)

    chunks = split_documents(docs)

    store_embeddings(
        chunks,
        file_path
    )

    latency = round(
        time.time() - start_time,
        2
    )

    logger.info(
        f"Document processed in {latency} seconds"
    )


# ================================
# AI SUMMARY
# ================================
@app.get("/reports/ai-summary/{user_id}")
def ai_summary(user_id: str):

    data = get_transactions(user_id)

    return {
        "summary": generate_summary(data)
    }


# ================================
# CATEGORY INSIGHTS
# ================================
@app.get("/reports/ai-category-insights/{user_id}")
def category(user_id: str):

    data = get_transactions(user_id)

    return {
        "insights": generate_category_insights(data)
    }


# ================================
# TREND ANALYSIS
# ================================
@app.get("/reports/ai-trend/{user_id}")
def trend(user_id: str):

    data = get_transactions(user_id)

    return {
        "trend": generate_trend_analysis(data)
    }


# ================================
# FAILURE ANALYSIS
# ================================
@app.get("/reports/ai-failures/{user_id}")
def failure(user_id: str):

    data = get_transactions(user_id)

    return {
        "failures": generate_failure_analysis(data)
    }


# ================================
# RAG UPLOAD WITH BACKGROUND TASK
# ================================
@app.post("/rag/upload")
def upload_doc(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):

    try:

        # FILE VALIDATION
        allowed_types = [
            "application/pdf",
            "text/plain",
            "text/csv"
        ]

        if file.content_type not in allowed_types:

            raise HTTPException(
                status_code=400,
                detail="Only PDF, TXT, CSV files are allowed"
            )

        file_path = f"temp_{file.filename}"

        # SAVE FILE
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        logger.info(
            f"File uploaded: {file.filename}"
        )

        # BACKGROUND PROCESSING
        background_tasks.add_task(
            process_document,
            file_path
        )

        return {
            "message": "File uploaded successfully. Background processing started."
        }

    except Exception as e:

        logger.error(
            f"Upload error: {str(e)}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ================================
# LIST DOCUMENTS
# ================================
@app.get("/rag/docs")
def get_rag_docs():

    docs = list_documents()

    return {
        "documents": docs
    }


# ================================
# DELETE DOCUMENT
# ================================
@app.delete("/rag/docs/{doc_id}")
def delete_rag_doc(doc_id: str):

    deleted = delete_document(doc_id)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return {
        "message": "Document deleted successfully"
    }


# ================================
# RAG QUERY
# ================================
@app.post("/rag/query")
def query_doc(query: str):

    start_time = time.time()

    try:

        docs = retrieve_docs(query)

        # NO RESULT HANDLING
        if not docs:

            latency = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"RAG query completed in {latency} seconds"
            )

            return {
                "answer": "No relevant information found in documents",
                "sources": []
            }

        # CONTEXT CREATION
        context = "\n".join([
            doc.page_content
            for doc in docs
        ])

        # LIMIT CONTEXT
        context = context[:2000]

        # SOURCE EXTRACTION
        sources = list(set([
            doc.metadata.get(
                "source",
                "unknown"
            )
            for doc in docs
        ]))

        # PROMPT
        prompt = f"""
        You are an AI assistant.

        Answer ONLY using the context below.

        If answer is not present,
        say "Not available".

        Context:
        {context}

        Question:
        {query}
        """

        response = client.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        latency = round(
            time.time() - start_time,
            2
        )

        logger.info(
            f"RAG query completed in {latency} seconds"
        )

        return {
            "answer": response["message"]["content"],
            "sources": sources
        }

    except Exception as e:

        logger.error(
            f"RAG query error: {str(e)}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )