from fastapi import APIRouter
from schemas.delete_schema import Delete_Collection
from services.delete_service import DeleteCollection
router=APIRouter()

del_collection=DeleteCollection()
@router.post("/delete_collection")
async def delete_collection(req:Delete_Collection):
    await del_collection.delete_collection(req.collection_name)

