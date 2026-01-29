# SES Email Lambda

This AWS Lambda function sends emails using Amazon SES. It accepts a JSON payload containing the email details.

## Usage

Invoke the lambda with the following JSON payload:

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from` | String | Yes | Sender email address (must be verified in SES) |
| `to` | String or List[String] | Yes | Recipient email address(es) |
| `subject` | String | Yes | Email subject line |
| `html` | String | No* | HTML body content |
| `text` | String | No* | Plain text body content |

\* At least one of `html` or `text` must be provided.

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient@example.com"],
  "subject": "Hello from Lambda",
  "text": "This is a test email.",
  "html": "<h1>This is a test email.</h1>"
}
```

### Error Responses

If parameters are missing, the lambda returns a 400 status code with a specific error message listing the missing fields:

```json
{
  "error": "Missing required parameters: from, subject"
}
```
