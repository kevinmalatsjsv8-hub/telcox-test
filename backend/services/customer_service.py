from repositories.customer_repository import CustomerRepository
from models.customer import Customer

class CustomerService:
    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repository = customer_repository

    def get_customer_data(self, customer_id: int) -> dict:
        """Get customer data by ID"""
        customer = self.customer_repository.get_customer_by_id(customer_id)
        if customer:
            return {
                'success': True,
                'data': customer.to_dict()
            }
        else:
            return {
                'success': False,
                'message': 'Customer not found'
            }

    def get_all_customers(self) -> list[dict]:
        """Get all customers"""
        customers = self.customer_repository.get_all_customers()
        return [customer.to_dict() for customer in customers]

    def create_customer(self, customer_data: dict) -> dict:
        """Create a new customer"""
        try:
            # Basic validation
            if not customer_data.get('name'):
                return {
                    'success': False,
                    'message': 'Customer name is required'
                }

            customer = self.customer_repository.create_customer(customer_data)
            return {
                'success': True,
                'data': customer.to_dict()
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error creating customer: {str(e)}'
            }

    def update_customer(self, customer_id: int, customer_data: dict) -> dict:
        """Update an existing customer"""
        try:
            customer = self.customer_repository.update_customer(customer_id, customer_data)
            if customer:
                return {
                    'success': True,
                    'data': customer.to_dict()
                }
            else:
                return {
                    'success': False,
                    'message': 'Customer not found'
                }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error updating customer: {str(e)}'
            }

    def delete_customer(self, customer_id: int) -> dict:
        """Delete a customer"""
        try:
            deleted = self.customer_repository.delete_customer(customer_id)
            if deleted:
                return {
                    'success': True,
                    'message': 'Customer deleted successfully'
                }
            else:
                return {
                    'success': False,
                    'message': 'Customer not found'
                }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error deleting customer: {str(e)}'
            }