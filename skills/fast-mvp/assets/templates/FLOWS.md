# Flows

## Use cases

### UC-01 {{Title}}
- **Actor:**
- **Goal:**
- **Preconditions:**
- **Main steps:**
  1.
- **Alternate / error paths:**
- **Postcondition:**

## User flow
```mermaid
flowchart TD
  A[Landing] --> B{Signed in?}
```

## Data flow
```mermaid
flowchart LR
  Browser -->|form submit| Action[Server action]
  Action -->|zod validate + auth check| DB[(Neon Postgres)]
  DB --> Action --> Browser
```

| UC | Reads | Writes | Auth check |
|---|---|---|---|

## Verification
| Check | Result | Fix made |
|---|---|---|
| Persona walk-through | | |
| Data completeness | | |
| Empty & error states | | |
| Core-loop length (interactions to first value) | | |
| Spec ↔ UC coverage | | |
