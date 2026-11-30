# Test scope

The current suite has 77 backend cases and 12 ML tests (89 total).
Pytest counts each parameter combination as a case, so these are not 89
separately written test functions. Counts include all collected cases, not
just a filtered selection. There are no skipped tests used to meet the cap.

| Area | Cases | Priority |
| --- | ---: | --- |
| Authentication and account flow | 13 | Signup, logout/login, password rejection, expired sessions, protected reads |
| Profiles | 6 | Persistence, ownership, invalid sessions, representative invalid inputs |
| Meals and database integrity | 20 | Create/edit/delete, dates, ownership, quantities, saved totals, database constraints |
| USDA search and portions | 12 | Relevant results, source descriptions, label servings, gram/ounce/household conversions |
| Energy and target suggestions | 18 | BMR/TDEE, gain/maintain/loss, pace, macro balance, eligibility checks |
| Recipes | 2 | Ownership, repeated edits, logging, historical meals after recipe deletion |
| Daily summary | 4 | Empty days, totals, overages, user isolation |
| Health | 2 | API and database availability |
| ML | 12 | Metrics, preprocessing, labels, uploads, small training/save/load smoke test |

## Tradeoffs

This is focused regression coverage, not an exhaustive validation matrix.
The reduced suite no longer separately checks every profile field boundary,
every activity multiplier or goal alias, extra food/preparation combinations,
older meals missing source metadata, nonexistent meal IDs, or summary behavior
before onboarding. Date filtering remains covered by moving a meal between
days and checking both meal lists and summaries. Manual and USDA quantity edits,
recipe history, session failures, and cross-user access checks remain covered.

Prioritize regression tests for data leaks, incorrect nutrition totals, failed
saves, and reproducible bugs. Revisit this scope when those risks change; the
case count is a maintenance budget, not a measure of authorship or quality.

## Run

From `backend/` in PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -q
```

From `ml/`:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Backend integration tests use the configured database and clean up their test
records. Run them against a development database. The ML smoke test uses
temporary files and does not overwrite the saved application model.
