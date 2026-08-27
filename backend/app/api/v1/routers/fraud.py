from fastapi import APIRouter
router=APIRouter()
@router.get('/claims')
def list_fraud(): return []