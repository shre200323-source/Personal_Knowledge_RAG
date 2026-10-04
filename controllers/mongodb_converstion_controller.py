from fastapi import APIRouter
from services.Mongodb_service import MongoService
router=APIRouter()
mongo_Service=MongoService()
@router.get("/get_conversation")
async def get_conversation_histroy():
    return await mongo_Service.get_conversations()
