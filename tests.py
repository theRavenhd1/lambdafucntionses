import sys
from unittest.mock import MagicMock
import types
import json
import unittest

# Mock boto3 before importing the module
mock_boto3 = MagicMock()
sys.modules['boto3'] = mock_boto3

# Load the extensionless module
module_name = 'seslambda'
with open(module_name) as f:
    source = f.read()

seslambda = types.ModuleType(module_name)
exec(source, seslambda.__dict__)

class TestSESLambda(unittest.TestCase):
    def test_missing_all(self):
        event = {}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        # Order of keys in missing_params list depends on insertion order in code
        expected_msg = "Missing required parameters: from, to, subject"
        self.assertEqual(body['error'], expected_msg)

    def test_missing_specific(self):
        # Missing 'subject'
        event = {'from': 'sender', 'to': 'recipient'}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        self.assertEqual(body['error'], "Missing required parameters: subject")

    def test_missing_content_only(self):
        # Missing html/text
        event = {'from': 'sender', 'to': 'recipient', 'subject': 'test'}
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 400)
        body = json.loads(result['body'])
        self.assertEqual(body['error'], "Missing content: please provide either html or text")

    def test_success(self):
        # Mock SES send_email response
        mock_ses = MagicMock()
        mock_ses.send_email.return_value = {'MessageId': '123'}
        mock_boto3.client.return_value = mock_ses

        event = {
            'from': 'sender',
            'to': 'recipient',
            'subject': 'test',
            'text': 'hello'
        }
        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 200)
        body = json.loads(result['body'])
        self.assertEqual(body['message'], 'Email sent successfully')

if __name__ == "__main__":
    unittest.main()
