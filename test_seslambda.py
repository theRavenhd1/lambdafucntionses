import sys
import types
import json
import unittest
from unittest.mock import MagicMock

# Mock boto3
sys.modules["boto3"] = MagicMock()

# Load code
with open("seslambda", "r") as f:
    code = f.read()

seslambda = types.ModuleType("seslambda")
exec(code, seslambda.__dict__)

class TestLambda(unittest.TestCase):
    def test_missing_subject(self):
        event = {
            'from': 'me@example.com',
            'to': 'you@example.com',
            # 'subject': 'missing',
            'text': 'hello'
        }
        result = seslambda.lambda_handler(event, None)
        body = json.loads(result['body'])
        self.assertEqual(result['statusCode'], 400)
        self.assertEqual(body['error'], "Missing required parameters: subject")

    def test_missing_to_and_from(self):
        event = {
            'subject': 'hello',
            'text': 'hello'
        }
        result = seslambda.lambda_handler(event, None)
        body = json.loads(result['body'])
        self.assertEqual(result['statusCode'], 400)
        self.assertIn('from', body['error'])
        self.assertIn('to', body['error'])
        # ensure we don't just dump everything
        self.assertNotIn('subject', body['error'])

    def test_missing_content(self):
        event = {
            'from': 'me@example.com',
            'to': 'you@example.com',
            'subject': 'hello'
        }
        result = seslambda.lambda_handler(event, None)
        body = json.loads(result['body'])
        self.assertEqual(result['statusCode'], 400)
        self.assertEqual(body['error'], "Missing required parameters: html or text")

    def test_success(self):
        event = {
             'from': 'me@example.com',
             'to': 'you@example.com',
             'subject': 'hello',
             'text': 'world'
        }
        # Mock send_email return
        sys.modules["boto3"].client.return_value.send_email.return_value = {'MessageId': '123'}

        result = seslambda.lambda_handler(event, None)
        self.assertEqual(result['statusCode'], 200)

if __name__ == '__main__':
    unittest.main()
