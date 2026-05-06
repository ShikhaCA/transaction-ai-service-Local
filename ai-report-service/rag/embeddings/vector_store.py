from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

#  Load embedding model
embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

#  Folder where FAISS index is stored
VECTOR_DB_PATH = "faiss_index"


# ================================
#  STORE EMBEDDINGS
# ================================
def store_embeddings(chunks):
    db = FAISS.from_documents(chunks, embedding_model)
    db.save_local(VECTOR_DB_PATH)


# ================================
#  LOAD EMBEDDINGS (FIXED)
# ================================
def load_vector_db():
    return FAISS.load_local(
        VECTOR_DB_PATH,
        embedding_model,
        allow_dangerous_deserialization=True  
    )