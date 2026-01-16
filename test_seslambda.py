import unittest
from unittest.mock import MagicMock, patch
import json
from seslambda import lambda_handler

class TestSESLambda(unittest.TestCase):

    def setUp(self):
        self.mock_ses = MagicMock()
        self.boto3_patcher = patch('boto3.client', return_value=self.mock_ses)
        self.boto3_patcher.start()

    def tearDown(self):
        self.boto3_patcher.stop()

    def test_success(self):
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'text': 'Test Body'
        }
        self.mock_ses.send_email.return_value = {'MessageId': '12345'}

        response = lambda_handler(event, None)

        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertEqual(body['message'], 'Email sent successfully')
        self.assertEqual(body['messageId'], '12345')

    def test_missing_required_fields(self):
        # Case 1: Missing 'subject'
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'text': 'Test Body'
        }
        response = lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        # Assert specific error message
        self.assertIn('Missing required parameters: subject', body['error'])

    def test_missing_content(self):
        # Case 2: Missing both 'html' and 'text'
        event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject'
        }
        response = lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertIn('Missing required parameters: html or text', body['error'])

    def test_multiple_missing_fields(self):
        # Case 3: Missing 'from' and 'subject'
        event = {
            'to': 'recipient@example.com',
            'text': 'Test Body'
        }
        response = lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertIn('from', body['error'])
        self.assertIn('subject', body['error'])

if __name__ == '__main__':
    unittest.main()
