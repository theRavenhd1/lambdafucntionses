# SES Lambda Function

This AWS Lambda function provides a simple interface for sending emails using Amazon Simple Email Service (SES). It accepts a JSON payload and handles the email transmission.

## Features

- Send HTML and/or text emails.
- Support for single or multiple recipients.
- Input validation.

## API Specification

The function expects a JSON event with the following structure:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from` | String | Yes | The email address of the sender. Must be verified in SES. |
| `to` | String or List[String] | Yes | The recipient email address(es). |
| `subject` | String | Yes | The subject line of the email. |
| `html` | String | No* | The HTML body of the email. |
| `text` | String | No* | The text body of the email. |

\* **Note**: At least one of `html` or `text` must be provided.

## Usage Examples

### 1. Send HTML Email

```json
{
  "from": "sender@example.com",
  "to": "recipient@example.com",
  "subject": "Welcome!",
  "html": "<h1>Hello</h1><p>Welcome to our service.</p>"
}
```

### 2. Send Text Email

```json
{
  "from": "sender@example.com",
  "to": "recipient@example.com",
  "subject": "Alert",
  "text": "System status: OK"
}
```

### 3. Multiple Recipients

```json
{
  "from": "sender@example.com",
  "to": ["user1@example.com", "user2@example.com"],
  "subject": "Update",
  "text": "Please check the dashboard."
}
```

## Error Handling

### "Missing required parameters"

If you receive the error:
`Missing required parameters. Please provide: from, to, subject, and either html or text content`

Please check the following:
1.  **`from`**: Is the sender address present?
2.  **`to`**: Is the recipient address (or list) present?
3.  **`subject`**: Is the subject line present?
4.  **Content**: Did you provide at least one of `html` or `text`?

## Development

### Requirements

- Python 3.x
- `boto3`

Install dependencies:
```bash
pip install -r requirements.txt
```

### Running Tests

To run the tests locally:

```bash
python3 tests/test_seslambda.py
```
