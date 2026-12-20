# GitHub Publication Checklist

## Completed local preparation

- [x] Application source verification
- [x] Independent offline regression suite
- [x] Pinned direct runtime dependencies
- [x] Architecture documentation
- [x] Business findings documentation
- [x] Reproducibility guide
- [x] Private artifact ignore rules
- [x] Preliminary Git index review

## Required manual review before publication

- [ ] Establish original dataset source and licensing terms.
- [ ] Confirm permission to publish aggregate test fixtures.
- [ ] Review all intended publication files for sensitive values.
- [ ] Review SQL scripts individually for account-specific details.
- [ ] Review existing Git commit history and any remote history.
- [ ] Confirm that environment examples contain only placeholders.
- [ ] Review screenshots for credentials and personal information.
- [ ] Confirm an appropriate license for original project code.
- [ ] Review the final list of staged files before committing.
- [ ] Explicitly approve GitHub publication.

## Private artifacts

Do not publish:

- .env
- AWS credentials or private keys
- Local virtual environments
- Raw and processed datasets
- Account-specific runtime configuration
- Private validation reports
- Historical notebooks containing unreviewed output

Git ignore rules do not remove information already present
in tracked files or commit history.

## Suggested publication scope

Review these files as the initial portfolio repository:

- app/streamlit_app.py
- src/ application Python files
- tests/test_module09_reliability.py
- tests/fixtures/analytics_regression_fixture.json,
  subject to dataset licensing review
- README.md
- REPRODUCIBILITY.md
- docs/
- requirements.txt
- requirements-runtime.txt
- .env.example, subject to placeholder review
- .gitignore

SQL scripts and historical notebook source may be added later
after individual review and sanitization.

## Local Git inspection

```bash
git status --short
git diff --cached --name-only
git ls-files
git log --all --oneline
```

Do not use git add . until the publication scope is approved.

No remote repository creation, commit, push or deployment
is performed by the documentation notebook cell.
