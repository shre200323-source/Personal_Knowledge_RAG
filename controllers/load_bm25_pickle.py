import pickle
from pathlib import Path
import os
from pathlib import Path

from rank_bm25 import BM25Okapi

class load_bm25_index:
    def load_bm25O_index(index_path):
        BASE_DIR = Path(__file__).resolve().parent.parent

        index_path = BASE_DIR/index_path
        #index_path = Path(__file__).resolve().parents[1] / "bm25_index.pkl"
        if not index_path.exists():
            print("WARNING: bm25_index.pkl not found. BM25 search disabled.")
            return None

        with index_path.open("rb") as file:
            return pickle.load(file)
        
    def create_bm250_index(self,chunks,Department):
        os.makedirs("./Pickle_Files", exist_ok=True)
        texts=[chunk.page_content for chunk in chunks]
        tokenized_text=[text.lower().split() for text in texts]
        bm25=BM25Okapi(tokenized_text)

        with open(f"./Pickle_Files/{Department}_bm25_index.pkl","wb") as f:
                pickle.dump({
                    "bm25":bm25,
                    "texts":texts
                },f)

        print("BM25 index created successfully")


    async def load_chunks_pkl():
        with open("chunks.pkl","rb") as file:
            chunks=pickle.load(file)
        return chunks
