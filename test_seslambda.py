import unittest
from unittest.mock import MagicMock, patch
import json
import sys
import types

# Mock boto3 before loading the script
sys.modules["boto3"] = MagicMock()

# Import seslambda file
with open('./seslambda') as f:
    code = compile(f.read(), "seslambda", 'exec')
    seslambda = types.ModuleType("seslambda")
    exec(code, seslambda.__dict__)

class TestSESLambda(unittest.TestCase):
    def test_missing_to(self):
        event = {
            'from': 'sender@example.com',
            'subject': 'Test Subject',
            'text': 'Test Body'
        }
        with patch('boto3.client') as mock_boto:
             response = seslambda.lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertEqual(body['error'], 'Missing required parameters: to')

    def test_missing_from(self):
        event = {
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Test Body'
        }
        with patch('boto3.client') as mock_boto:
             response = seslambda.lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertEqual(body['error'], 'Missing required parameters: from')

    def test_missing_multiple(self):
        event = {
            # missing from
            # missing to
            'subject': 'Test Subject',
            'text': 'Test Body'
        }
        with patch('boto3.client') as mock_boto:
             response = seslambda.lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertEqual(body['error'], 'Missing required parameters: from, to')

    def test_missing_content(self):
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject'
            # missing html and text
        }
        with patch('boto3.client') as mock_boto:
             response = seslambda.lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertEqual(body['error'], 'Missing required parameters: html or text')

    def test_success(self):
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Test Body'
        }

        # Setup mock return
        mock_ses = MagicMock()
        mock_ses.send_email.return_value = {'MessageId': '12345'}

        with patch('boto3.client', return_value=mock_ses) as mock_boto_client:
             response = seslambda.lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertEqual(body['message'], 'Email sent successfully')
        self.assertEqual(body['messageId'], '12345')

if __name__ == '__main__':
    unittest.main()
