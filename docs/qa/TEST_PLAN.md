# TeamLoom — Test plan & checklist

**Version:** v02-lite (final-year build)  
**Environment:** Local dev — `python manage.py runserver` (default `http://127.0.0.1:8000/`)

**Automated coverage:** Run `python manage.py test` from the repository root. Manual cases below extend that with UI and edge behaviour.

## Legend

- **P0** — Blocker (cannot demo / data loss / security)
- **P1** — Major (broken main flow)
- **P2** — Minor (cosmetic, edge case)

## 1. Smoke & navigation

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| N-01 | Home loads | Open `/` | Home page, latest open projects if any | P1 |
| N-02 | Navbar links | Click Projects, Search (if visible), Login/Register | Correct routes, no 500 | P1 |
| N-03 | Footer / layout | Resize window narrow ↔ wide | Readable layout, Bootstrap collapse works | P2 |

## 2. Authentication

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| A-01 | Register valid user | `/accounts/register/` → unique username, strong password | Account created, logged in, redirect to dashboard or success path | P0 |
| A-02 | Register duplicate username | Same username again | Clear validation error, no crash | P1 |
| A-03 | Login valid | `/accounts/login/` | Session established, dashboard accessible | P0 |
| A-04 | Login invalid password | Wrong password | Error message, not logged in | P1 |
| A-05 | Logout | Logout from menu | Session cleared, restricted pages redirect to login | P0 |

## 3. Profile

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| P-01 | Profile auto-created | After register, open own profile | Profile page loads | P1 |
| P-02 | Edit profile | `/accounts/profile/edit/` → save | Fields persist, success message | P1 |
| P-03 | Public profile | Open `/accounts/profile/<username>/` | Read-only view for another user if applicable | P2 |

## 4. Projects

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| PR-01 | Project list | `/projects/` | List renders; search box works | P1 |
| PR-02 | Create project (auth) | Create → fill required fields → submit | Redirect to detail; owner in members | P0 |
| PR-03 | Project detail | Open `/projects/<id>/` | Title, description, owner link | P1 |
| PR-04 | Edit project (owner) | Edit as owner | Changes saved | P0 |
| PR-05 | Edit project (non-owner) | Attempt edit URL as non-owner | 404 or forbidden behaviour | P1 |

## 5. Search & dashboard

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| S-01 | Global search | `/search/?q=<keyword>` | Relevant projects/profiles or empty state | P1 |
| S-02 | Dashboard (auth) | `/dashboard/` | Created + joined project sections | P1 |
| S-03 | Dashboard (guest) | Open `/dashboard/` logged out | Redirect to login | P1 |

## 6. Non-functional (PoC scope)

| ID | Case | Notes | Priority |
|----|------|-------|----------|
| F-01 | CSRF on forms | Submit forms normally | No 403 on legitimate POST | P0 |
| F-02 | Messages framework | After create/update | User-visible flash message | P2 |

## 7. Join requests & membership

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| J-01 | Send join request | Non-member, open project → submit request | Pending request; owner can open inbox | P0 |
| J-02 | Owner inbox | `/projects/<id>/requests/` as owner | Pending requests listed | P1 |
| J-03 | Accept | Owner accepts | Requester added to `members` | P0 |
| J-04 | Reject | Owner rejects | Status rejected; user not added | P1 |
| J-05 | GET join URL | Open join URL with GET | 404 (POST only) | P2 |

## 8. Discussion board

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| D-01 | Member post | Member submits discussion form | Post visible on detail page | P0 |
| D-02 | Non-member blocked | Stranger POSTs discussion | Redirect; no new post | P1 |

## 9. Notifications (in-app)

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| N10-01 | Poll API | Logged-in `GET /notifications/poll/` | JSON with `unread_count` and `latest` | P1 |
| N10-02 | Mark read | `POST /notifications/<id>/read/` | `{"ok": true}`; item marked read | P2 |
| N10-03 | Guests blocked | Anonymous poll | Redirect to login | P1 |
| N10-04 | Navbar badge | Trigger join or discussion; wait ~10 s | Unread badge updates in navbar dropdown | P2 |

## 10. Milestones

| ID | Case | Steps | Expected | Priority |
|----|------|-------|----------|----------|
| M-01 | Member add milestone | Member submits milestone form on project detail | Milestone listed; progress badge shows 0/1 or updated count | P0 |
| M-02 | Non-member blocked | Stranger POSTs milestone create | Redirect; no new milestone | P1 |
| M-03 | Update status | Member sets milestone to Completed | Status badge updates; completed/total ratio changes; member notified | P1 |
| M-04 | Delete milestone | Owner or creator deletes via detail page | Milestone removed; success message | P2 |

## 11. Automated tests (mapping)

| Automated test module | Roughly covers (manual IDs) |
|------------------------|----------------------------|
| `accounts.tests` | P-01 (signal), A-01, A-02, A-03, A-05 |
| `core.tests` | N-01, S-01, S-02, S-03 |
| `projects.tests` | PR-01, PR-02, PR-05, J-01, J-03, J-05, D-01, D-02, M-01, M-02, M-03 |
| `notifications.tests` | N10-01–N10-03 |

## Sign-off (optional)

| Role | Name | Date | Notes |
|------|------|------|-------|
| QA | Team #CIT310_01_26_13 | 2026-06-01 | TL-RUN-003: automated 23/23 pass; see TEST_EXECUTION_NOTES |
| Dev lead | | | TL-RUN-001 manual walkthrough: pending final sign-off |
