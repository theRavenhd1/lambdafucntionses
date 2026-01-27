# SES Lambda Function

A Python-based AWS Lambda function for sending emails via Amazon SES (Simple Email Service).

## Features

- Send HTML and/or Text emails.
- Support for multiple recipients.
- Input validation.
- JSON response format.

## Usage

The Lambda function expects a JSON payload with the following parameters.

### Request Payload

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `from` | String | Yes | The sender's email address. Must be verified in SES. |
| `to` | String or List[String] | Yes | The recipient's email address(es). |
| `subject` | String | Yes | The email subject line. |
| `html` | String | No* | The HTML body of the email. |
| `text` | String | No* | The text body of the email. |

\* **Note:** At least one of `html` or `text` must be provided.

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient1@example.com", "recipient2@example.com"],
  "subject": "Hello from SES Lambda",
  "html": "<h1>Hello!</h1><p>This is a test email.</p>",
  "text": "Hello! This is a test email."
}
```

### Response Format

**Success (200 OK):**

```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Email sent successfully\", \"messageId\": \"<SES_MESSAGE_ID>\"}"
}
```

**Error (400 Bad Request):**

```json
{
  "statusCode": 400,
  "body": "{\"error\": \"Missing required parameters. Please provide: from, to, subject, and either html or text content\"}"
}
```

## Setup

The function requires `boto3` and appropriate IAM permissions to send emails via SES.
