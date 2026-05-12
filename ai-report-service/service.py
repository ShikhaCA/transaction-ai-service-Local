import time
import logging
import ollama

from sqlalchemy import text

from database import SessionLocal
from config import OLLAMA_MODEL


# ================================
# LOGGER
# ================================
logger = logging.getLogger(__name__)


# ================================
# DOCKER OLLAMA CONNECTION
# ================================
client = ollama.Client(
    host="http://host.docker.internal:11434"
)


# ================================
# GET TRANSACTIONS
# ================================
def get_transactions(user_id: str):

    db = SessionLocal()

    try:

        result = db.execute(
            text(
                "SELECT amount, category, status FROM transactions WHERE user_id = :uid"
            ),
            {"uid": user_id}
        )

        return [dict(row._mapping) for row in result]

    finally:
        db.close()


# ================================
# PREPROCESS
# ================================
def preprocess(data):

    if not data:
        return {"message": "No transaction data available"}

    total = sum(item["amount"] for item in data)

    category_map = {}

    for item in data:

        cat = item["category"]

        category_map[cat] = (
            category_map.get(cat, 0)
            + item["amount"]
        )

    return {
        "total_spending": total,
        "category_breakdown": category_map,
        "sample_records": data[:10]
    }


# ================================
# SUMMARY
# ================================
def generate_summary(data):

    start_time = time.time()

    structured_data = preprocess(data)

    prompt = f"""
    Analyze this financial data:
    {structured_data}
    """

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    latency = round(time.time() - start_time, 2)

    logger.info(
        f"AI Summary generated in {latency} seconds"
    )

    return response["message"]["content"]


# ================================
# CATEGORY INSIGHTS
# ================================
def generate_category_insights(data):

    start_time = time.time()

    structured_data = preprocess(data)

    prompt = f"""
    Provide category insights:
    {structured_data}
    """

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    latency = round(time.time() - start_time, 2)

    logger.info(
        f"Category insights generated in {latency} seconds"
    )

    return response["message"]["content"]


# ================================
# TREND ANALYSIS
# ================================
def generate_trend_analysis(data):

    start_time = time.time()

    structured_data = preprocess(data)

    prompt = f"""
    Analyze spending trends:
    {structured_data}
    """

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    latency = round(time.time() - start_time, 2)

    logger.info(
        f"Trend analysis generated in {latency} seconds"
    )

    return response["message"]["content"]


# ================================
# FAILURE ANALYSIS
# ================================
def generate_failure_analysis(data):

    start_time = time.time()

    if not data:
        return "No transaction data available."

    failed = [
        item for item in data
        if item["status"].lower() == "failed"
    ]

    if not failed:
        return "No failed transactions found."

    prompt = f"""
    Analyze failed transactions:
    {failed}

    Provide:
    - reasons
    - patterns
    - suggestions
    """

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    latency = round(time.time() - start_time, 2)

    logger.info(
        f"Failure analysis generated in {latency} seconds"
    )

    return response["message"]["content"]