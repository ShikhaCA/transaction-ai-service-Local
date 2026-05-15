import re
import uuid
import weaviate

from langchain_community.vectorstores import Weaviate
from langchain_huggingface import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

client = weaviate.Client(
    url="http://weaviate:8080"
)

INDEX_NAME = "TransactionDocs"

uploaded_documents = []


def clean_metadata(metadata):

    cleaned = {}

    for key, value in metadata.items():

        new_key = re.sub(
            r'[^A-Za-z0-9_]',
            '_',
            key
        )

        cleaned[new_key] = str(value)

    return cleaned


def store_embeddings(chunks, filename="unknown"):

    for chunk in chunks:

        chunk.metadata = clean_metadata(
            chunk.metadata
        )

        chunk.metadata["document_name"] = filename


    Weaviate.from_documents(
        documents=chunks,
        embedding=embedding_model,
        client=client,
        by_text=False,
        index_name=INDEX_NAME,
        text_key="text"
    )

    uploaded_documents.append({
        "id": str(uuid.uuid4()),
        "filename": filename
    })


def load_vector_db():

    vector_db = Weaviate(
        client=client,
        index_name=INDEX_NAME,
        text_key="text",
        embedding=embedding_model,
        by_text=False
    )

    return vector_db


def list_documents():

    return uploaded_documents


def delete_document(doc_id):

    global uploaded_documents

    for doc in uploaded_documents:

        if doc["id"] == doc_id:

            uploaded_documents = [
                d for d in uploaded_documents
                if d["id"] != doc_id
            ]

            return True

    return False