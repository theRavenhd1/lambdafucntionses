## 2026-02-05 - specific-api-errors
**Learning:** Developers are users too. Generic API error messages (e.g., "Missing parameters") cause friction by forcing developers to context switch to documentation. Returning precise errors listing exactly which fields are missing (e.g., "Missing: from, subject") eliminates guesswork and speeds up integration.
**Action:** In future API validations, dynamically construct error messages to list the specific missing or invalid fields instead of using static generic text.
