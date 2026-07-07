# TeamLoom — Test execution notes

Record each formal test **run** so you can prove QA happened even before Git history is complete.

## How to rerun automated regression

From the repository root (same folder as `manage.py`):

```bash
python manage.py test -v 2
```

Expected: **23 tests**, exit code **0** (see run TL-RUN-003 below).

---

## Template (copy per run)

```
Run ID:     TL-RUN-____
Date:       YYYY-MM-DD
Tester:     
Environment: Windows / macOS / Linux — Python __.__ — Django (see requirements if any)
Branch/commit: <local / main / commit hash if available>
Server:     python manage.py runserver → http://127.0.0.1:8000/

Scope:      Full smoke / Regression after fix / Pre-PoC only

Summary:
- Pass: 
- Fail: 
- Blocked: 

Failed cases (ID from TEST_PLAN.md):
- 

Notes / follow-ups:
- 
```

---

## Recorded runs

### TL-RUN-002 — Automated regression (django test)

| Field | Value |
|--------|--------|
| **Run ID** | TL-RUN-002 |
| **Date** | 2026-05-20 |
| **Tester** | Automated (`python manage.py test`) |
| **Environment** | Windows — Python 3.x — Django 5.2.x (project venv) |
| **Branch/commit** | _(fill at submission time)_ |
| **Scope** | All tests in `accounts`, `core`, `projects`, `notifications` apps |
| **Summary** | **Pass: 20** — **Fail: 0** — **Blocked: 0** |
| **Failed cases** | _(none)_ |
| **Notes** | Runtime ~27s on dev machine including test DB create/migrate destroy. Covers auth registration/login/logout, profile signal, dashboard/search guards, project create + permission, join request + owner notification hook, accept member, discussion member vs non-member, notification poll + mark-read. Pre-milestone baseline. |

### TL-RUN-003 — Automated regression after milestones (django test)

| Field | Value |
|--------|--------|
| **Run ID** | TL-RUN-003 |
| **Date** | 2026-06-01 |
| **Tester** | Automated (`python manage.py test`) |
| **Environment** | Windows — Python 3.x — Django 5.2.x (project venv) |
| **Branch/commit** | Final version two |
| **Scope** | Full suite: `accounts`, `core`, `projects`, `notifications` (includes milestone tests) |
| **Summary** | **Pass: 23** — **Fail: 0** — **Blocked: 0** |
| **Failed cases** | _(none)_ |
| **Notes** | Adds `test_milestone_create_by_member`, `test_milestone_blocked_for_non_member`, `test_milestone_complete_notifies_members`. Re-verified 2026-06-18: 23/23 OK (~78s on dev machine). Runtime varies by hardware (~34–80s). |

### TL-RUN-001 — Manual / UI smoke (checklist)

| Field | Value |
|--------|--------|
| **Run ID** | TL-RUN-001 |
| **Date** | 2026-05-20 |
| **Tester** | _(assign: e.g. Hiruni)_ |
| **Environment** | Local browser + `runserver` |
| **Scope** | TEST_PLAN sections 1–10 (navigation through milestones) + spot-check section 9 (navbar notifications dropdown, join inbox UI) |
| **Summary** | **Pass:** _(fill after walkthrough)_ — **Fail:** _(...)_ |
| **Notes** | Use distinct demo usernames so register tests do not collide. For A-04, PR-04, and M-04, run manually once per release. Complete sign-off before final viva. |

---

## Build history

| Date | Run ID | Outcome | Notes |
|------|--------|---------|-------|
| 2026-05-20 | TL-RUN-002 | Pass | Django automated suite: 20/20 (pre-milestone) |
| 2026-06-01 | TL-RUN-003 | Pass | Django automated suite: 23/23 (final version two) |
| 2026-06-18 | TL-RUN-003 | Pass | Re-verification: 23/23 |
| 2026-05-20 | TL-RUN-001 | Pending / Partial | Complete sign-off cells after manual walkthrough |
