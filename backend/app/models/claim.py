from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String
from app.db.base import Base
class Claim(Base):__tablename__='claims';id:Mapped[int]=mapped_column(Integer,primary_key=True)