## 2024-05-22 - Specific API Error Messages
**Learning:** Generic "missing parameters" errors frustrate developers by forcing them to check documentation or trial-and-error. Specific messages listing exactly what's missing (e.g., "Missing required parameters: subject") drastically improve DX.
**Action:** When validating API inputs, always list the specific missing or invalid fields in the error response, rather than a generic catch-all message.
