from flask import Blueprint, jsonify, request
from services.customer_service import CustomerService
from config.db.config import get_db_session, close_db_session
from repositories.customer_repository import CustomerRepository

customer_bp = Blueprint('customer', __name__)

def get_customer_service():
  
    session = get_db_session()
    repository = CustomerRepository(session)
    return CustomerService(repository), session

@customer_bp.route('/api/customer/<int:customer_id>', methods=['GET'])
def get_customer_data(customer_id):

    try:
        service, session = get_customer_service()
        result = service.get_customer_data(customer_id)

        if result['success']:
            return jsonify(result)
        else:
            return jsonify(result), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Unexpected error: {str(e)}'
        }), 500
    finally:
        close_db_session()

@customer_bp.route('/api/customers', methods=['GET'])
def get_all_customers():
   
    try:
        service, session = get_customer_service()
        customers = service.get_all_customers()
        return jsonify({
            'success': True,
            'data': customers
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Unexpected error: {str(e)}'
        }), 500
    finally:
        close_db_session()

@customer_bp.route('/api/customer', methods=['POST'])
def create_customer():
    """Create a new customer"""
    try:
        customer_data = request.get_json()
        service, session = get_customer_service()
        result = service.create_customer(customer_data)

        if result['success']:
            return jsonify(result), 201
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Unexpected error: {str(e)}'
        }), 500
    finally:
        close_db_session()

@customer_bp.route('/api/customer/<int:customer_id>', methods=['PUT'])
def update_customer(customer_id):
    """Update an existing customer"""
    try:
        customer_data = request.get_json()
        service, session = get_customer_service()
        result = service.update_customer(customer_id, customer_data)

        if result['success']:
            return jsonify(result)
        else:
            return jsonify(result), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Unexpected error: {str(e)}'
        }), 500
    finally:
        close_db_session()

@customer_bp.route('/api/customer/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    """Delete a customer"""
    try:
        service, session = get_customer_service()
        result = service.delete_customer(customer_id)

        if result['success']:
            return jsonify(result)
        else:
            return jsonify(result), 404

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Unexpected error: {str(e)}'
        }), 500
    finally:
        close_db_session()