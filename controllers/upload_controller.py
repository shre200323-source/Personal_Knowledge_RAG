from fastapi import APIRouter, UploadFile, File,Form
from services.chromadb import ChromaDBService
from services.document_service import DocumentService
from controllers.load_bm25_pickle import load_bm25_index
from database.insert_department import create_department
import asyncio

import os
import shutil

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

document_service = DocumentService()

load_bm25index=load_bm25_index()

@router.post("/upload")
async def upload_file(
    Department: str = Form(...),
    file: UploadFile = File(...)
    
):
    COLLECTION_NAME=f"{Department}_Database"
    CHROMA_PATH=f"./Vector_DB/{Department}.db"
    chromadb_service = ChromaDBService(COLLECTION_NAME=COLLECTION_NAME,CHROMA_PATH=CHROMA_PATH)
    print("Entering upload_file")

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    try:

        # Save file
        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        file_size = os.path.getsize(file_path)

        if file_size == 0:
            raise ValueError(
                "Uploaded file is empty"
            )

        # Process PDF
        chunks = await document_service.process(
            file_path=file_path,
            file_name=file.filename
        )

        print(
            f"Created {len(chunks)} chunks"
        )

        # Chroma
        await asyncio.to_thread(
            chromadb_service.add_documents,
            chunks
        )

        # BM25
        await asyncio.to_thread(
            load_bm25index.create_bm250_index,
            chunks,
            Department
           
        )
        await create_department(name=Department,pdf_name=file.filename)
        return {
            "message":
                "File uploaded and indexed successfully",
            "filename":
                file.filename,
            "chunks":
                len(chunks)
        }
        
    except Exception as e:

        print("UPLOAD ERROR:")
        print(type(e).__name__)
        print(str(e))

        raise