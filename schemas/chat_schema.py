from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    conversation_id:str
    question:str

class MetadataSource(BaseModel):
    file_name: Optional[str] = None
    page: Optional[int] = None
    chunk_index: Optional[int] = None
    score: Optional[float] = None


class ChatResponse(BaseModel):
    answer: str
    metadata_source: list[MetadataSource] = []
    

    