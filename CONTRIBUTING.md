# Team workflow

Michelle sets up the shared repository, pushes the baseline and invites Maxine and Melwin with write access. Use your own GitHub account and an email linked to that account. Never share credentials or commit as another team member.

## Start your own work

Accept the repository invitation in your own GitHub account. Clone the shared repository. In the repository root, check your identity and start from current main. Replace YOUR-BRANCH with your assigned name in the [tracker](docs/contributions.md).

```sh
git clone https://github.com/MichelleDevasia/AI-100-PS-095.git
cd AI-100-PS-095
git config user.name
git config user.email
git switch main
git pull --ff-only origin main
git switch -c YOUR-BRANCH
```

If the identity is wrong, set `git config --local user.name "Your name"` and `git config --local user.email "Your GitHub-linked email"` before committing.

## Make a reviewable contribution

Use the draft as a starting point. Verify your business rules, add an independent calculation and expand your test scenarios with explicit inputs and expected outputs. Keep the engine implementation for later weeks.

Example for Maxine after editing her own files:

```sh
python -m unittest discover -v
git add docs/business_rules/registration_allocation.md tests/test_registration_allocation.py
git diff --cached
git commit -m "docs: verify allocation shares and vacancy scenarios"
git push -u origin HEAD
```

Melwin uses `billing_payments` and Michelle uses `settlement_reporting` in the corresponding file names. Choose a message describing your changes.

Open a pull request into main, add the assigned reviewer and include rule IDs, calculations and open questions. Add links to the tracker in your own row. Resolve feedback on the same branch. Use **Create a merge commit** to preserve individual commits. Check merged authors with `git shortlog -sne --no-merges main`. Do not push private data or generated reports.
