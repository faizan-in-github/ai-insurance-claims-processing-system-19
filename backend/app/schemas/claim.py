from pydantic import BaseModel
class ClaimCreate(BaseModel): policy_number:str; description:str