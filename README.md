# AWS SES Lambda Function

A Python-based AWS Lambda function to send emails using Amazon SES.

## Overview
This AWS Lambda function sends emails using Amazon Simple Email Service (SES). It accepts a JSON payload containing sender, recipient, subject, and body content (HTML or Text).

## Usage

### Request Payload

The function expects the input `event` to be a JSON object with the following fields:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `from` | String | Yes | The email address of the sender. Must be verified in SES. |
| `to` | String or List | Yes | Recipient email address(es). |
| `subject` | String | Yes | The subject line of the email. |
| `html` | String | No* | The HTML body of the email. |
| `text` | String | No* | The plain text body of the email. |

\* **Note**: You must provide at least one of `html` or `text`.

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient1@example.com", "recipient2@example.com"],
  "subject": "Weekly Update",
  "html": "<h1>Weekly Update</h1><p>Here is the news...</p>",
  "text": "Weekly Update\nHere is the news..."
}
```

### Response

**Success (200 OK)**

```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Email sent successfully\", \"messageId\": \"0100017...\"}"
}
```

**Error (400 Bad Request)**

Occurs when required parameters are missing.

```json
{
  "statusCode": 400,
  "body": "{\"error\": \"Missing required parameters. Please provide: from, to, subject, and either html or text content\"}"
}
```

## Setup

Ensure your Lambda function execution role has permissions to `ses:SendEmail`.
