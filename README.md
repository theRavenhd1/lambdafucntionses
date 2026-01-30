# SES Email Lambda Function

A lightweight AWS Lambda function for sending emails using Amazon Simple Email Service (SES).

## Features
- Sends HTML and/or Text emails
- Supports single or multiple recipients
- Validates input parameters and provides specific error messages for missing fields

## Usage

The function expects a JSON payload (the Lambda event) with the following structure:

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from` | String | Yes | The sender's email address (must be verified in SES) |
| `to` | String or List[String] | Yes | Recipient email address(es) |
| `subject` | String | Yes | Email subject line |
| `html` | String | No* | HTML body content |
| `text` | String | No* | Plain text body content |

\* At least one of `html` or `text` must be provided.

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient1@example.com", "recipient2@example.com"],
  "subject": "Weekly Update",
  "html": "<h1>Hello!</h1><p>This is your weekly update.</p>",
  "text": "Hello! This is your weekly update."
}
```

### Response

**Success (200 OK):**
```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Email sent successfully\", \"messageId\": \"...\"}"
}
```

**Error (400 Bad Request):**
```json
{
  "statusCode": 400,
  "body": "{\"error\": \"Missing required parameters: from, subject\"}"
}
```

## Testing

A test suite is provided in `tests.py`. It uses `unittest` and mocks `boto3` to verify logic without making actual AWS calls.

```bash
python3 tests.py
```
