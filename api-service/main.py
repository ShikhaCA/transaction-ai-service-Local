from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, APIRouter
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import SessionLocal, engine

from ai_client import (
    get_ai_summary,
    get_category_insights,
    get_trend_analysis,
    get_failure_analysis,
    query_document
)

# Worker setup
# import sys
# import os
# sys.path.append(os.path.abspath("../worker-service"))
# from ..worker import start_worker

# ✅ Logging setup
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ================================
# 🟢 CREATE TABLES
# ================================
models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# ================================
# 🟢 STANDARD RESPONSE
# ================================
def success_response(data=None, message="Success"):
    return {
        "status": "success",
        "message": message,
        "data": data
    }


# ================================
# 🟢 GLOBAL ERROR HANDLERS
# ================================
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    logger.error(f"HTTP Error: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    logger.error(f"Validation Error: {exc.errors()}")
    return JSONResponse(
        status_code=400,
        content={
            "status": "error",
            "message": "Validation failed",
            "details": exc.errors()
        },
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request, exc):
    logger.error(f"Unexpected Error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": "Internal server error",
            "details": str(exc)
        },
    )


# ================================
# 🟢 ROUTER
# ================================
router = APIRouter(prefix="/api/v1")


# ================================
# 🟢 DB DEPENDENCY
# ================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ================================
# 🟢 HEALTH CHECK
# ================================
@app.get("/")
def home():
    return {"message": "API Service Running 🚀"}


# ================================
# 🟢 CREATE RECORD
# ================================
@router.post("/records")
def create(data: schemas.TransactionCreate, db: Session = Depends(get_db)):
    logger.info(f"Creating record for user: {data.user_id}")
    obj = crud.create_transaction(db, data)
    return success_response(obj, "Record created successfully")


# ================================
# 🟢 GET ALL RECORDS
# ================================
@router.get("/records")
def get_all_records(db: Session = Depends(get_db)):
    logger.info("Fetching all records")
    return success_response(crud.get_all(db), "Records fetched successfully")


# ================================
# 🟢 GET SINGLE RECORD
# ================================
@router.get("/records/{id}")
def get_record(id: str, db: Session = Depends(get_db)):
    logger.info(f"Fetching record ID: {id}")
    obj = crud.get_one(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return success_response(obj, "Record fetched successfully")


# ================================
# 🟢 UPDATE RECORD
# ================================
@router.put("/records/{id}")
def update_record(id: str, data: schemas.TransactionCreate, db: Session = Depends(get_db)):
    logger.info(f"Updating record ID: {id}")
    obj = crud.update_transaction(db, id, data)
    if not obj:
        raise HTTPException(status_code=404, detail="Record not found")
    return success_response(obj, "Record updated successfully")


# ================================
# 🟢 DELETE RECORD
# ================================
@router.delete("/records/{id}")
def delete_record(id: str, db: Session = Depends(get_db)):
    logger.info(f"Deleting record ID: {id}")
    obj = crud.delete_transaction(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return success_response({"deleted": True}, "Record deleted successfully")


# ================================
# 🟢 AI SUMMARY
# ================================
@router.get("/ai-summary/{user_id}")
def ai_summary(user_id: str):
    logger.info(f"AI Summary for user: {user_id}")
    return success_response(get_ai_summary(user_id), "AI summary generated")


# ================================
# 🟢 CATEGORY INSIGHTS
# ================================
@router.get("/ai-category-insights/{user_id}")
def category_insights(user_id: str):
    logger.info(f"Category insights for user: {user_id}")
    return success_response(get_category_insights(user_id), "Category insights generated")


# ================================
# 🟢 TREND ANALYSIS
# ================================
@router.get("/ai-trend/{user_id}")
def ai_trend(user_id: str):
    logger.info(f"Trend analysis for user: {user_id}")
    return success_response(get_trend_analysis(user_id), "Trend analysis generated")


# ================================
# 🟢 AI FAILURES
# ================================
@router.get("/ai-failures/{user_id}")
def ai_failures(user_id: str):
    logger.info(f"Failure analysis for user: {user_id}")
    return success_response(get_failure_analysis(user_id), "Failure analysis generated")


# ================================
# 🟢 RAG QUERY
# ================================
@router.get("/api/query-doc")
def query_doc(query: str):
    logger.info(f"RAG query: {query}")
    return success_response(query_document(query), "Query result generated")


# ================================
# 🟢 RAG UPLOAD → WORKER
# ================================
@router.post("/api/upload-doc")
def upload_doc(file: UploadFile = File(...)):
    logger.info(f"Uploading file: {file.filename}")

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())

    # start_worker(file_path)

    return success_response(
        {"file": file.filename},
        "File uploaded and processing started"
    )


# ================================
# 🟢 INCLUDE ROUTER
# ================================
app.include_router(router)