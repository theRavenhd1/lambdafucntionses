import unittest
import sys
from unittest.mock import MagicMock
import types
import json
import os

# Mock boto3 before importing seslambda
sys.modules['boto3'] = MagicMock()

# Import extensionless file manually
seslambda = types.ModuleType("seslambda")
with open("./seslambda", "r") as f:
    source_code = f.read()
exec(source_code, seslambda.__dict__)

class TestSesLambda(unittest.TestCase):
    def test_missing_params(self):
        event = {}
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertIn('Missing required parameters', body['error'])

    def test_success(self):
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Test Body'
        }
        # Mock SES client
        # We need to ensure we mock the boto3 that seslambda imported
        # Since we mocked sys.modules['boto3'], it should be the same object
        mock_boto3 = sys.modules['boto3']
        mock_ses = MagicMock()
        mock_ses.send_email.return_value = {'MessageId': '12345'}
        mock_boto3.client.return_value = mock_ses

        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 200)

if __name__ == '__main__':
    unittest.main()
