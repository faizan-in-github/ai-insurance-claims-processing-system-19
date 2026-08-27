from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer
from app.db.base import Base
class FraudScore(Base):__tablename__='fraud_scores';id:Mapped[int]=mapped_column(Integer,primary_key=True)