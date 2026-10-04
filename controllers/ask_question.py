from fastapi import APIRouter,Depends
from services.rag_service import RAGService
from schemas.chat_schema import ChatRequest,ChatResponse
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from services.retrieval_cache import cache_retrieval
from config import SECRET_KEY,ALGORITHM
from controllers.auth import get_current_user
from controllers.llm_controllers import Inject_to_LLM
from services.cache_redis_embeddings import semantic_cache_retrieval
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


router=APIRouter()


@router.post("/answer")
async def get_answer(request:ChatRequest,current_user:dict = Depends(get_current_user)):
  Department = current_user["department"]
  print('Department:'+Department)
  rag_ser=RAGService(Department)
  cache_doc=semantic_cache_retrieval(question=request.question)
  if cache_doc is None:
    result = await rag_ser.rag_service(
        request.question,
        request.conversation_id
    )
  else:
    answer = Inject_to_LLM(request.question, cache_doc)

    result = {
        "answer": answer,
        "metadata_source": []
    }

  return ChatResponse(
    answer=result["answer"],
    metadata_source=result["metadata_source"]
  )