from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String
from app.db.base import Base
class Notification(Base):__tablename__='notifications';id:Mapped[int]=mapped_column(Integer,primary_key=True)