# TeamLoom — QA & documentation pack

**Project:** TeamLoom (CIT310)  
**Team:** #CIT310_01_26_13  
**Purpose:** Central place for **test planning**, **execution records**, **defect tracking**, and **demo rehearsal**—for coursework evidence and team coordination.

## Contents

| File | Use |
|------|-----|
| [TEST_PLAN.md](TEST_PLAN.md) | Planned test cases and pass criteria |
| [BUG_LOG.md](BUG_LOG.md) | Issues found, severity, status, retest |
| [TEST_EXECUTION_NOTES.md](TEST_EXECUTION_NOTES.md) | Run-by-run results (manual + automated) |
| [POC_DEMO_SCRIPT.md](POC_DEMO_SCRIPT.md) | Short script for video / live demo rehearsal |

## Run automated tests

From the repo root (`manage.py` directory):

```bash
python manage.py test -v 2
```

As of TL-RUN-003 (see [TEST_EXECUTION_NOTES.md](TEST_EXECUTION_NOTES.md)), the suite contains **23** tests across `accounts`, `core`, `projects`, and `notifications`.

## Setup & run app (manual)

End-user setup instructions live at the **repository root**:

- [`../../How to Run.txt`](../../How to Run.txt) (path from repo root: `How to Run.txt`)

## Maintainer

Update execution notes and BUG_LOG whenever you complete a test cycle or close defects. For final submission, export to PDF if your module requires formal reports.
