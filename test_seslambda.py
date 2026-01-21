import sys
from unittest.mock import MagicMock

# Mock boto3 before importing the module
sys.modules['boto3'] = MagicMock()

import importlib.machinery
import types
import unittest
import json
from unittest.mock import patch

# Load module from source file without extension
loader = importlib.machinery.SourceFileLoader('seslambda', './seslambda')
seslambda = types.ModuleType(loader.name)
loader.exec_module(seslambda)

class TestSesLambda(unittest.TestCase):
    def setUp(self):
        self.valid_event = {
            'from': 'sender@example.com',
            'to': 'recipient@example.com',
            'subject': 'Test Subject',
            'html': '<p>Hello</p>',
            'text': 'Hello'
        }

    def test_missing_sender(self):
        event = self.valid_event.copy()
        del event['from']
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        error_msg = json.loads(response['body'])['error']
        self.assertEqual(error_msg, "Missing required parameters: from")

    def test_missing_content(self):
        event = self.valid_event.copy()
        del event['html']
        del event['text']
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        error_msg = json.loads(response['body'])['error']
        self.assertEqual(error_msg, "Missing required parameters: html or text")

    def test_multiple_missing(self):
        event = self.valid_event.copy()
        del event['from']
        del event['subject']
        response = seslambda.lambda_handler(event, None)
        self.assertEqual(response['statusCode'], 400)
        error_msg = json.loads(response['body'])['error']
        self.assertEqual(error_msg, "Missing required parameters: from, subject")

    @patch('boto3.client')
    def test_success(self, mock_boto):
        # We need to re-mock boto3.client here because we mocked the whole module earlier
        mock_ses = MagicMock()
        # Configure the mock that seslambda uses
        seslambda.boto3.client.return_value = mock_ses
        mock_ses.send_email.return_value = {'MessageId': '12345'}

        response = seslambda.lambda_handler(self.valid_event, None)
        self.assertEqual(response['statusCode'], 200)

if __name__ == '__main__':
    unittest.main()
