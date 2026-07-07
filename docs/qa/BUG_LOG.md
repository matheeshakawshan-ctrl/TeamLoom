# TeamLoom — Bug / issue log

Use one row per defect or change request. **ID** can be `BUG-001`, `BUG-002`, …

For cycles with **no recorded defects**, add a short entry under **Verification (no defect)** so examiners still see traceability.

## Log

| ID | Date found | Page / feature | Steps to reproduce | Expected | Actual | Severity (P0–P2) | Owner | Status | Verified date |
|----|--------------|----------------|--------------------|----------|--------|------------------|-------|--------|----------------|

_(No rows yet — add BUG-xxx rows when manual or automated runs find regressions.)_

## Verification (no defect)

| Ref | Date | Scope | Evidence | Notes |
|-----|------|--------|----------|-------|
| TL-RUN-002 | 2026-05-20 | Automated regression (`python manage.py test`) | 20 passed, 0 failed | Covers auth, core pages, projects, join flow, discussion permissions, notifications API. |
| TL-RUN-003 | 2026-06-01 | Final version two (`python manage.py test`) | 23 passed, 0 failed | Adds milestone CRUD, permissions, milestone notifications. |

---

## Status meanings

- **Open** — Not fixed / not merged  
- **Fixed** — Fix in codebase; awaiting retest  
- **Verified** — Retested OK  
- **Won’t fix** — PoC scope / duplicate / by design (document reason in Notes)

## Notes

- Prefer repro steps that name URLs (e.g. `/projects/<id>/join/`) and user role (owner vs stranger).
- After fixing a BUG-xxx, add **Verified date** and reference the run ID in TEST_EXECUTION_NOTES.md.
