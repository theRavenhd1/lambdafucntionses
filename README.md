# AWS SES Email Lambda

A lightweight AWS Lambda function for sending emails via Amazon Simple Email Service (SES).

## Usage

The function expects a JSON payload with the following parameters:

### Request Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from` | String | Yes | The verified SES sender email address. |
| `to` | String/List | Yes | Recipient email address(es). |
| `subject` | String | Yes | The email subject line. |
| `html` | String | No* | The HTML body content. |
| `text` | String | No* | The plain text body content. |

*\*At least one of `html` or `text` must be provided.*

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient@example.com"],
  "subject": "Hello from Lambda",
  "html": "<h1>Hello!</h1><p>This is a test email.</p>",
  "text": "Hello! This is a test email."
}
```

### Response

**Success (200):**
```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Email sent successfully\", \"messageId\": \"...\"}"
}
```

**Error (400/500):**
```json
{
  "statusCode": 400,
  "body": "{\"error\": \"Missing required parameters...\"}"
}
```
