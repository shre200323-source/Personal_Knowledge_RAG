from sentence_transformers import SentenceTransformer
from sentence_transformers import CrossEncoder
from datetime import datetime , timedelta , timezone
CHUNK_SIZE=5000
CHUNK_OVERLAP=500
CHROMA_PATH="./chroma2.db"
COLLECTION_NAME = "POLICY_COLLECTION"
model=SentenceTransformer(
    "all-MiniLM-L6-v2"
)
reranker=CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)
k=10

MONGO_URI = "mongodb://localhost:27017"
MONGODB_DB="RAG_DB"
MONGODB_COLLECTION="Conversation_History"

SECRET_KEY="mysecret123"
ALGORITHM="HS256"
expire = datetime.now(timezone.utc)+timedelta(minutes=5)