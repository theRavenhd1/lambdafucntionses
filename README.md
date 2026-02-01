# AWS SES Lambda Function

A simple AWS Lambda function to send emails using Amazon SES.

## Features

- Sends emails via AWS SES
- Supports both HTML and Text content
- Validates required parameters
- Returns descriptive error messages

## Usage

The Lambda function expects a JSON event payload with the following structure:

### Request Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from` | String | Yes | The sender's email address |
| `to` | String or List[String] | Yes | Recipient email address(es) |
| `subject` | String | Yes | Email subject line |
| `html` | String | No* | HTML body content |
| `text` | String | No* | Plain text body content |

\* *At least one of `html` or `text` must be provided.*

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

**Success (200 OK):**
```json
{
  "message": "Email sent successfully",
  "messageId": "0100017000..."
}
```

**Error (400 Bad Request):**
```json
{
  "error": "Missing required parameters: subject. Must provide either 'html' or 'text' content"
}
```
