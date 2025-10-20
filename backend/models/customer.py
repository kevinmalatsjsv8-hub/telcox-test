from sqlalchemy import Column, Integer, String, DECIMAL
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

class Customer(Base):
    __tablename__ = 'customers'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    balance = Column(DECIMAL(10, 2), nullable=False, default=0.00)
    data_consumption = Column(DECIMAL(10, 2), nullable=False, default=0.00)  # in GB
    minutes_consumption = Column(Integer, nullable=False, default=0)  # in minutes

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'balance': float(self.balance),
            'data_consumption': float(self.data_consumption),
            'minutes_consumption': self.minutes_consumption
        }