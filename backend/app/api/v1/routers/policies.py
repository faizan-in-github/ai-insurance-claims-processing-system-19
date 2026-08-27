from fastapi import APIRouter
router=APIRouter()
@router.get('/{policy_number}/validate')
def validate(policy_number:str): return {'is_active':True}