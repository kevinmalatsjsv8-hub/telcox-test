from sqlalchemy.orm import Session
from models.customer import Customer

class CustomerRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_customer_by_id(self, customer_id: int) -> Customer:
        """Retrieve a customer by ID"""
        return self.session.query(Customer).filter(Customer.id == customer_id).first()

    def get_all_customers(self) -> list[Customer]:
        """Retrieve all customers"""
        return self.session.query(Customer).all()

    def create_customer(self, customer_data: dict) -> Customer:
        """Create a new customer"""
        customer = Customer(**customer_data)
        self.session.add(customer)
        self.session.commit()
        self.session.refresh(customer)
        return customer

    def update_customer(self, customer_id: int, customer_data: dict) -> Customer:
        """Update an existing customer"""
        customer = self.get_customer_by_id(customer_id)
        if customer:
            for key, value in customer_data.items():
                if hasattr(customer, key):
                    setattr(customer, key, value)
            self.session.commit()
            self.session.refresh(customer)
        return customer

    def delete_customer(self, customer_id: int) -> bool:
        """Delete a customer by ID"""
        customer = self.get_customer_by_id(customer_id)
        if customer:
            self.session.delete(customer)
            self.session.commit()
            return True
        return False