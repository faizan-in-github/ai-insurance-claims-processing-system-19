from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String
from app.db.base import Base
class Document(Base):__tablename__='documents';id:Mapped[int]=mapped_column(Integer,primary_key=True)