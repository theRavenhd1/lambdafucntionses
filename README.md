# SES Lambda Function

This Lambda function sends emails using AWS SES.

## Usage

The function expects a JSON event with the following parameters:

*   **from** (required): The sender's email address.
*   **to** (required): The recipient's email address (string or list of strings).
*   **subject** (required): The email subject.
*   **html** (optional): The HTML content of the email.
*   **text** (optional): The text content of the email.

**Note:** You must provide either `html` or `text` content (or both).

### Example Event

```json
{
  "from": "sender@example.com",
  "to": "recipient@example.com",
  "subject": "Hello World",
  "text": "This is a test email."
}
```
