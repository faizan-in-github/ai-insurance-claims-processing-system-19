from pydantic import BaseModel
class UserCreate(BaseModel): email:str; full_name:str; role:str; password:str