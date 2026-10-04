from langchain_community.retrievers import BM25Retriever
from rank_bm25 import BM25Okapi
import pickle

class bm25_indexing:
    def __init__(self):
        pass

    def bm25_index(self,chunks,filepath,filename):
        tokenized_chunks=[
            chunk["text"].lower().split()
            for chunk in chunks
        ]
        bm25=BM25Okapi(tokenized_chunks)
        with open("bm25_index.pkl","wb") as file:
            pickle.dump(bm25,file)

        with open("all_chunks.pkl","wb") as file:
            pickle.dump(chunks,file)


