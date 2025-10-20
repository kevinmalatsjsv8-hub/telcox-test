import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the backend directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from app import app

class TestTelcoXAPI(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    @patch('app.get_db_connection')
    def test_get_customer_data_success(self, mock_get_db_connection):
        # Mock the database connection and cursor
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_get_db_connection.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor

        # Mock the query result
        mock_cursor.fetchone.return_value = {
            'name': 'Juan Pérez',
            'balance': 150.50,
            'data_consumption': 25.3,
            'minutes_consumption': 120
        }

        # Make the request
        response = self.app.get('/api/customer/1')
        data = response.get_json()

        # Assertions
        self.assertEqual(response.status_code, 200)
        self.assertTrue(data['success'])
        self.assertEqual(data['data']['name'], 'Juan Pérez')
        self.assertEqual(data['data']['balance'], 150.50)
        self.assertEqual(data['data']['data_consumption'], 25.3)
        self.assertEqual(data['data']['minutes_consumption'], 120)

        # Verify database calls
        mock_cursor.execute.assert_called_once_with(
            "SELECT name, balance, data_consumption, minutes_consumption FROM customers WHERE id = %s",
            (1,)
        )
        mock_connection.close.assert_called_once()

    @patch('app.get_db_connection')
    def test_get_customer_data_not_found(self, mock_get_db_connection):
        # Mock the database connection and cursor
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_get_db_connection.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor

        # Mock the query result (no customer found)
        mock_cursor.fetchone.return_value = None

        # Make the request
        response = self.app.get('/api/customer/999')
        data = response.get_json()

        # Assertions
        self.assertEqual(response.status_code, 404)
        self.assertFalse(data['success'])
        self.assertEqual(data['message'], 'Customer not found')

        mock_connection.close.assert_called_once()

    @patch('app.get_db_connection')
    def test_get_customer_data_database_error(self, mock_get_db_connection):
        # Mock the database connection to raise an error
        mock_get_db_connection.side_effect = Exception("Database connection failed")

        # Make the request
        response = self.app.get('/api/customer/1')
        data = response.get_json()

        # Assertions
        self.assertEqual(response.status_code, 500)
        self.assertFalse(data['success'])
        self.assertIn('Unexpected error', data['message'])

if __name__ == '__main__':
    unittest.main()