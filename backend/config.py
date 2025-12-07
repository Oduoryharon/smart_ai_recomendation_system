import os

# ------------------------
# MariaDB configuration
# ------------------------
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://backend_user:haron2508@localhost:3306/smart_recomendation"
)

# ------------------------
# ChromaDB configuration
# ------------------------
CHROMADB_SETTINGS = {
    "persist_dir": os.getenv("CHROMA_PERSIST_DIR", "./chroma_storage")
}

# ------------------------
# Embedding model
# ------------------------
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# ------------------------
# JWT Secret (optional)
# ------------------------
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")

if __name__ == "__main__":
    print("Config loaded successfully!")
    print("DATABASE_URL:", DATABASE_URL)
    print("CHROMA_PERSIST_DIR:", CHROMADB_SETTINGS["persist_dir"])
    print("EMBEDDING_MODEL:", EMBEDDING_MODEL)
