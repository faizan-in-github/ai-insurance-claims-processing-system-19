from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String,Boolean
from app.db.base import Base
class Policy(Base):__tablename__='policies';id:Mapped[int]=mapped_column(Integer,primary_key=True)