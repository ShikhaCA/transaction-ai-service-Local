import threading
import shutil
import requests

# AI service URL
AI_SERVICE_URL = "http://127.0.0.1:8001"


def process_document(file_path):
    try:
        print(f"📄 Processing started for: {file_path}")

        with open(file_path, "rb") as f:
            files = {"file": f}
            response = requests.post(
                f"{AI_SERVICE_URL}/rag/upload",
                files=files
            )

        print("✅ Processing done:", response.json())

    except Exception as e:
        print("❌ Worker Error:", str(e))


# ================================
# 🟢 START BACKGROUND TASK
# ================================
def start_worker(file_path):
    thread = threading.Thread(target=process_document, args=(file_path,))
    thread.start()