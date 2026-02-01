import sys
import unittest
from unittest.mock import MagicMock
import types
import json

# Mock boto3 before importing the module
sys.modules['boto3'] = MagicMock()

# Load the source file
def load_module(module_name, file_path):
    with open(file_path, 'r') as f:
        source_code = f.read()
    module = types.ModuleType(module_name)
    exec(source_code, module.__dict__)
    return module

seslambda = load_module('seslambda', 'seslambda')

class TestSesLambda(unittest.TestCase):
    def test_missing_all(self):
        event = {}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        expected = "Missing required parameters: from, to, subject. Must provide either 'html' or 'text' content"
        self.assertEqual(body['error'], expected)

    def test_missing_subject(self):
        event = {'from': 'a', 'to': 'b', 'text': 'c'}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        expected = "Missing required parameters: subject"
        self.assertEqual(body['error'], expected)

    def test_missing_content(self):
        event = {'from': 'a', 'to': 'b', 'subject': 'c'}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        expected = "Must provide either 'html' or 'text' content"
        self.assertEqual(body['error'], expected)

    def test_success(self):
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Hello world'
        }
        # Mock the ses client send_email method return value
        mock_ses = sys.modules['boto3'].client.return_value
        mock_ses.send_email.return_value = {'MessageId': '12345'}

        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 200)
        body = json.loads(result['body'])
        self.assertEqual(body['message'], 'Email sent successfully')

if __name__ == '__main__':
    unittest.main()
