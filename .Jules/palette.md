## 2024-05-23 - Granular API Error Messages
**Learning:** Even for backend services, providing specific validation errors (e.g., "Missing: 'to', 'subject'") instead of generic ones dramatically improves the developer experience by reducing debugging time.
**Action:** Always accumulate validation errors and return them all at once or be specific about what is missing, rather than using a generic "invalid input" message.
