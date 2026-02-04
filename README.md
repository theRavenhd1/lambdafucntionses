# lambdafucntionses

A simple AWS Lambda function for sending emails using Amazon SES (Simple Email Service).

## Usage

This function expects a JSON payload with the following parameters:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `from` | String | Yes | The email address of the sender. Must be verified in SES. |
| `to` | String or List | Yes | The email address(es) of the recipient(s). |
| `subject` | String | Yes | The subject line of the email. |
| `html` | String | No* | The HTML body of the email. |
| `text` | String | No* | The plain text body of the email. |

\* **Note:** At least one of `html` or `text` must be provided.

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

## Response

- **Success (200):** Returns a JSON object with a success message and the SES Message ID.
- **Error (400):** Returns a JSON object with an error message listing missing required parameters.
- **Error (500):** Returns a JSON object with the internal server error message.
