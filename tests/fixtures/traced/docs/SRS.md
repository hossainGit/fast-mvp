# StudyStreak — Software Requirements Specification

## 3. Functional requirements

### FR-01 Sign up with email  (UC-01) · Must
A visitor can create an account with an email address.
Acceptance criteria:
- Given a new email, when the visitor submits the form, then they land on the dashboard.

### FR-02 Create a habit  (UC-02) · Must
The signed-in user can create a habit with a name.
Acceptance criteria:
- Given the dashboard, when the user saves a habit named "Read", then it appears in the list.

### FR-03 Mark a habit done for today  (UC-03) · Must
The signed-in user can mark one of their habits as done today.
Acceptance criteria:
- Given a habit not done today, when the user taps "Done", then today's count increases by 1.
- Given another user's habit ID, when a request tries to mark it, then the server rejects it with 403.

### FR-04 Share a streak image  (UC-03) · Could
Nice to have; MVPs usually cut this.
