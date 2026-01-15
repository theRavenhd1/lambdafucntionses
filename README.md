# SES Lambda Function

A simple AWS Lambda function to send emails using Amazon SES.

## 🎨 Overview
This function accepts a JSON payload and sends an email via AWS SES. It handles both HTML and Text content and supports multiple recipients.

## 🚀 Usage

### Event Structure
The Lambda function expects the following JSON event structure:

```json
{
  "from": "sender@example.com",
  "to": ["recipient@example.com"],
  "subject": "Email Subject",
  "html": "<h1>Hello!</h1>",
  "text": "Hello!"
}
```

### Parameters
- `from` (required): The sender's email address (must be verified in SES).
- `to` (required): A string or list of recipient email addresses.
- `subject` (required): The email subject line.
- `html` (optional): The HTML body content.
- `text` (optional): The text body content.

*Note: You must provide either `html` or `text` (or both).*

## ⚠️ Requirements
- The lambda execution role must have permissions to call `ses:SendEmail`.
- `boto3` is required (standard in AWS Lambda Python runtimes).
