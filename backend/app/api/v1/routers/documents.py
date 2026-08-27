from fastapi import APIRouter
router=APIRouter()
@router.get('/{claim_id}/documents')
def list_docs(claim_id:int): return []