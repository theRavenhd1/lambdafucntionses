# lambdafucntionses

A Python AWS Lambda function for sending emails via Amazon SES.

## Usage

The function expects a JSON payload with the following parameters:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `from` | String | Yes | The email address of the sender (must be verified in SES). |
| `to` | String/List | Yes | The recipient email address(es). |
| `subject` | String | Yes | The subject line of the email. |
| `html` | String | No* | The HTML content of the email body. |
| `text` | String | No* | The plain text content of the email body. |

\* *At least one of `html` or `text` must be provided.*

### Example Payload

```json
{
  "from": "sender@example.com",
  "to": ["recipient@example.com"],
  "subject": "Test Email",
  "html": "<h1>Hello</h1><p>This is a test email.</p>",
  "text": "Hello, This is a test email."
}
```

### Error Handling

If required parameters are missing, the API returns a 400 status code with a specific error message listing the missing fields:

```json
{
  "error": "Missing required parameters: from, subject"
}
```
