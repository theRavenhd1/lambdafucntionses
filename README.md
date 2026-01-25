# SES Lambda Function

A lightweight AWS Lambda function for sending emails via Amazon SES (Simple Email Service).

## Usage

This function expects a JSON payload with the following structure.

### Request Format

```json
{
  "from": "sender@example.com",
  "to": ["recipient@example.com"],
  "subject": "Email Subject",
  "html": "<p>HTML content</p>",
  "text": "Text content"
}
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from`    | String | Yes      | Verified SES sender email address |
| `to`      | String or List | Yes | Recipient email address(es) |
| `subject` | String | Yes      | Email subject line |
| `html`    | String | No*      | HTML body content |
| `text`    | String | No*      | Plain text body content |

\* *At least one of `html` or `text` must be provided.*

### Response

**Success (200 OK)**

```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Email sent successfully\", \"messageId\": \"...\"}"
}
```

**Error (400 Bad Request)**

```json
{
  "statusCode": 400,
  "body": "{\"error\": \"Missing required parameters. Please provide: from, to, subject, and either html or text content\"}"
}
```

## Developer Notes

- The function handles `recipients` (`to` field) as either a single string or a list of strings.
- Ensure the execution role has `ses:SendEmail` permissions.
