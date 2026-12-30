---
name: work-on-a-ticket
description: "Works a Jira or Linear ticket end to end: fetches it, branches, implements with tests, updates it and creates a PR. Use when implementing a Jira or Linear ticket from reading it through updating it and opening a PR."
---

`$ARGUMENTS` below stands for what the user wrote with the request.

# Ticket Workflow

Work on ticket: $ARGUMENTS

## Instructions

### 1. Read the Ticket

First, fetch and understand the ticket:

```
Use the JIRA/Linear MCP tools to:
- Get ticket details (title, description, acceptance criteria)
- Check linked tickets or epics
- Review any comments or attachments
```

Summarize:
- What needs to be done
- Acceptance criteria
- Any blockers or dependencies

### 2. Explore the Codebase

Before coding:
- Search for related code
- Understand the current implementation
- Identify files that need changes

### 3. Create a Branch

```bash
git checkout -b {initials}/{ticket-id}-{brief-description}
```

### 4. Implement the Changes

- Follow project patterns (check relevant skills)
- Write tests first (TDD)
- Make incremental commits

### 5. Update the Ticket

As you work (show each comment or status change first and make it only after approval):
- Add comments with progress updates
- Update status (In Progress → In Review)
- Log any blockers or questions

### 6. Create PR and Link

When ready:
- Create PR with `gh pr create` (show the text first and create it after approval)
- Link the PR to the ticket
- Add ticket ID to PR title: `feat(PROJ-123): description`

### 7. If You Find a Bug

If you discover an unrelated bug while working:
1. Tell the user and create a new ticket only if they agree
2. Link it to the current ticket if related
3. Note it in the PR description
4. Continue with original task

## Example Workflow

```
Me: /ticket PROJ-123

Claude:
1. Fetching PROJ-123 from JIRA...
   Title: Add user profile avatar upload
   Description: Users should be able to upload a profile picture...
   Acceptance Criteria:
   - [ ] Upload button on profile page
   - [ ] Support JPG/PNG up to 5MB
   - [ ] Show loading state during upload

2. Searching codebase for profile-related code...
   Found: src/screens/Profile/ProfileScreen.tsx
   Found: src/components/Avatar/Avatar.tsx

3. Creating branch: cw/PROJ-123-avatar-upload

4. [Implements feature with TDD approach]

5. After your OK: updating JIRA status to "In Review"...
   Adding comment: "Implementation complete, PR ready for review"

6. After your OK: creating PR and linking to PROJ-123...
   PR #456 created: feat(PROJ-123): add avatar upload to profile
```

<!-- Changed by Cheezer AI, 2026-12-28: shows comments, status changes, tickets and pull requests first -->
