# GitHub Actions CI/CD: Intermediate to Advanced Learning Plan

A phase-by-phase roadmap for the 8 topics beyond the beginner starter pipeline. You can continue using your existing `actions-playground` repository for every topic.

---

## 1. Linting & Code Formatting (Beginner+)

**Goal:** Catch style issues and common bugs automatically before code review.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **1.1 Local Setup** | Install `ruff` and understand linting vs. formatting | Lets you catch issues instantly on your machine before waiting for CI | Run `ruff check .` and `ruff format --check .` locally | 20 min |
| **1.2 CI Integration** | Add a `lint` job alongside `test` in `ci.yml` | Keeps every contributor's code consistent and stops messy PRs early | Push a messy file and watch the `lint` job fail | 25 min |
| **1.3 Config & Rules** | Customize rules with `pyproject.toml` | Prevents noisy false alarms while enforcing the rules your team cares about | Ignore one rule intentionally and verify it passes | 20 min |

---

## 2. Real Deployment / CD (Intermediate)

**Goal:** Move from uploading a zip artifact to deploying a live running site or app.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **2.1 Static Site First** | Deploy a simple HTML page using GitHub Pages | Gives you a fast, zero-cost way to see real live deployment end-to-end | Publish a live `github.io` URL on push to `main` | 30 min |
| **2.2 App Hosting Setup** | Connect a host (Render, Vercel, or AWS) and store deploy tokens in Secrets | Mirrors how real backend and web apps ship securely to the cloud | Trigger a cloud deploy manually or via webhook | 45 min |
| **2.3 Automated Release** | Chain `deploy` behind `needs: [lint, test]` | Ensures broken or unformatted code never replaces your live site | Merge a PR and confirm the live URL updates automatically | 30 min |

---

## 3. Environments & Approvals (Intermediate)

**Goal:** Separate `staging` from `production` and prevent accidental live releases.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **3.1 Create Environments** | Set up `staging` and `production` in repo **Settings → Environments** | Keeps test credentials and live keys strictly separated | Assign distinct environment-specific variables/secrets | 25 min |
| **3.2 Pipeline Chaining** | Configure `deploy-staging` to run before `deploy-production` | Lets you verify changes on a safe preview copy before users see them | Watch `staging` deploy automatically on merge to `main` | 30 min |
| **3.3 Approval Gate** | Add Required Reviewers to the `production` environment | Adds a human safety check before irreversible live changes ship | Pause a run, click **Review deployments → Approve**, and finish | 20 min |

---

## 4. Docker in CI/CD (Intermediate)

**Goal:** Package your app and exact runtime into a container image.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **4.1 Write a Dockerfile** | Containerize your Python app and test it locally | Eliminates "it works on my machine" bugs across different computers | Run `docker build` and `docker run` on your machine | 40 min |
| **4.2 Build in CI** | Build the Docker image inside GitHub Actions with Buildx | Catches broken Dockerfiles on pull requests before merge | Verify the image builds cleanly on every PR | 30 min |
| **4.3 Push to Registry** | Authenticate and push images to GitHub Container Registry (GHCR) or Docker Hub | Stores ready-to-run builds that any server or cloud can pull quickly | Tag and push `:latest` and commit-SHA images on merge to `main` | 45 min |

---

## 5. Reusable Workflows (Intermediate)

**Goal:** Share one YAML pipeline across multiple repositories without copy-pasting.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **5.1 Add `workflow_call`** | Turn a workflow into a reusable template accepting inputs and secrets | Lets you define best practices once instead of rewriting YAML | Create a reusable `python-ci-template.yml` | 30 min |
| **5.2 Call Locally** | Invoke the reusable workflow from a caller YAML in the same repo | Keeps complex workflow files short, readable, and easier to debug | Pass `python-version` as an input and confirm it runs | 25 min |
| **5.3 Cross-Repo Sharing** | Call the template from a second practice repository | Lets you update CI for dozens of projects from a single file | Maintain CI in one place and run it from both repos | 30 min |

---

## 6. Scheduled & Manual Runs (Intermediate)

**Goal:** Run nightly checks, cleanup tasks, or one-click automations on demand.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **6.1 Manual Triggers** | Add `workflow_dispatch` with text, boolean, or choice inputs | Gives teammates safe one-click tasks without needing terminal access | Run a workflow from the Actions tab with custom inputs | 25 min |
| **6.2 Cron Schedules** | Configure `on: schedule` with UTC cron syntax | Automates recurring health checks, backups, and stale-data cleanup | Schedule a daily health check or report workflow | 25 min |
| **6.3 Conditional Behavior** | Use `github.event_name` to branch behavior for scheduled vs. manual runs | Reuses one workflow safely for multiple triggers without duplicate YAML | Log different output depending on how the workflow started | 20 min |

---

## 7. Security & Dependency Scans (Advanced)

**Goal:** Catch vulnerable packages, leaked secrets, and risky code automatically.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **7.1 Dependabot** | Add `.github/dependabot.yml` for Python packages and GitHub Actions | Keeps dependencies patched against newly discovered vulnerabilities | Enable automated update PRs and review one | 25 min |
| **7.2 Secret Scanning** | Turn on secret scanning and push protection in repo Settings | Stops API keys and passwords from accidentally leaking into Git history | Understand how GitHub blocks accidental key commits | 20 min |
| **7.3 CodeQL / Audits** | Add CodeQL analysis or `pip-audit` to your CI workflow | Spots insecure coding patterns and risky libraries before deployment | Run a static security scan and inspect the **Security** tab | 45 min |

---

## 8. Rollbacks & Release Tags (Advanced)

**Goal:** Ship versioned releases (`v1.0.0`) and recover quickly when a deploy breaks.

| Phase | Focus | Why It Matters | Hands-on Milestone | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| **8.1 Tag-Based Triggers** | Trigger release workflows on `push.tags: ["v*"]` | Separates routine commits on `main` from official public releases | Push `git tag v1.0.0` and watch the release job run | 30 min |
| **8.2 GitHub Releases** | Auto-generate release notes and attach artifacts/images | Creates a clear, downloadable history of every version you ship | Publish a versioned release entry in the **Releases** tab | 30 min |
| **8.3 Rollback Workflow** | Create a manual `rollback.yml` taking a previous tag/version input | Cuts downtime when a bad release reaches production | Simulate a bad release and roll back to `v1.0.0` in one click | 45 min |

---

## Recommended Order

1. **Start simple:** Topic 1 (Linting) → Topic 6 (Scheduled & Manual Runs)
2. **Go live safely:** Topic 2 (Real Deployment) → Topic 3 (Environments & Approvals)
3. **Scale up:** Topic 4 (Docker) → Topic 5 (Reusable Workflows)
4. **Production-ready:** Topic 7 (Security Scans) → Topic 8 (Rollbacks & Release Tags)