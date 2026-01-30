## 2026-01-30 - Backend Error Messages are UX
**Learning:** In backend-only repositories, Developer Experience (DX) *is* the User Experience. Generic error messages ("Missing parameters") frustrate users (developers) by forcing them to guess what's wrong. Specific, actionable errors ("Missing: 'from', 'subject'") respect the user's time and cognitive load.
**Action:** When working on backend code, always treat error responses as UI text. Ensure they are specific, actionable, and help the user self-correct immediately.
