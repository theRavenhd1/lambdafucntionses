# SES Lambda Function

A simple AWS Lambda function for sending emails using Amazon SES (Simple Email Service).

## Usage

The function expects a JSON payload with the following parameters:

### Parameters

| Field     | Type             | Required | Description                                      |
|-----------|------------------|----------|--------------------------------------------------|
| `from`    | String           | Yes      | The email address of the sender.                 |
| `to`      | String or List   | Yes      | Recipient email address or list of addresses.    |
| `subject` | String           | Yes      | Subject line of the email.                       |
| `html`    | String           | No*      | HTML content of the email body.                  |
| `text`    | String           | No*      | Plain text content of the email body.            |

\* At least one of `html` or `text` must be provided.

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

### Responses

**Success (200 OK):**

```json
{
  "message": "Email sent successfully",
  "messageId": "0100017..."
}
```

**Error (400 Bad Request):**

```json
{
  "error": "Missing required parameters: subject, to"
}
```
or
```json
{
  "error": "Missing email content: provide either \"html\" or \"text\""
}
```
