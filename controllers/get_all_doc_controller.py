from fastapi import APIRouter
from services.get_complete_doc import GetCompleteDoc

router=APIRouter()

@router.post("/write_all_doc")
def write_all_doc():
    getcompletedoc=GetCompleteDoc()
    return getcompletedoc.complete_doc()