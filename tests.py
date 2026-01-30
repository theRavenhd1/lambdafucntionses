import unittest
from unittest.mock import MagicMock
import sys
import types
import json

# Mock boto3 before loading the module
sys.modules['boto3'] = MagicMock()

# Load the extensionless source file
with open('seslambda', 'r') as f:
    source_code = f.read()

seslambda = types.ModuleType('seslambda')
exec(source_code, seslambda.__dict__)

class TestLambdaHandler(unittest.TestCase):
    def test_missing_from_parameter(self):
        # Missing 'from'
        event = {
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Hello world'
        }
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        print(f"\nMissing 'from' Error: {body['error']}")
        self.assertEqual(body['error'], "Missing required parameters: from")

    def test_missing_multiple_parameters(self):
        # Missing 'from' and 'subject'
        event = {
            'to': 'recipient@example.com',
            'text': 'Hello world'
        }
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        print(f"\nMissing multiple Error: {body['error']}")
        self.assertEqual(body['error'], "Missing required parameters: from, subject")

    def test_missing_content(self):
        # Missing html and text
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject'
        }
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        print(f"\nMissing content Error: {body['error']}")
        self.assertEqual(body['error'], "Missing required parameters: html or text")

if __name__ == '__main__':
    unittest.main()
