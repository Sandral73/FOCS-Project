# Collaborating with Git and GitHub

This guide covers the standard workflow for contributing to a shared repository, managing branches, and reviewing code.

---

## 1. Initial Setup (One-Time)

If you are joining an existing project, start by cloning the repository to your local machine and setting up your virtual environment.

```bash
# Clone the repository
git clone https://github.com/Sandral73/FOCS-Project.git
cd FOCS-Project

# Set up and activate the Python virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install project dependencies
pip install -r requirements.txt
```

---

## 2. The Core Collaboration Loop

Never commit directly to the `main` branch. Instead, create a dedicated branch for every new feature, bug fix, or documentation update.

### Step 1: Sync your local `main` branch
Before starting new work, make sure your local `main` branch has the latest changes from GitHub.

```bash
git checkout main
git pull origin main
```

### Step 2: Create a new branch
Create and switch to a descriptively named branch (e.g., `feature/user-auth` or `fix/login-bug`).

```bash
git checkout -b feature/your-feature-name
```

### Step 3: Make changes and commit
Write your code, run tests, and save your progress in logical, well-described commits.

```bash
# Check which files have been modified
git status

# Stage your changes
git add .

# Commit with a clear, concise message
git commit -m "Add user authentication endpoint"
```

*(Note: If you installed new Python packages, update `requirements.txt` via `pip freeze > requirements.txt` before committing.)*

### Step 4: Push your branch to GitHub
Upload your local branch to the remote repository on GitHub.

```bash
git push -u origin feature/your-feature-name
```

---

## 3. Pull Requests (PRs) and Code Review

Once your branch is pushed, you propose merging it into `main` through a Pull Request.

1. **Open a PR:** Navigate to the repository on GitHub. You will usually see a banner prompting you to **"Compare & pull request"** for your recently pushed branch.
2. **Describe your changes:** Write a clear title and summary explaining *what* changed and *why*. Link any related GitHub Issues (e.g., `Closes #12`).
3. **Request a review:** Assign a teammate to review your code.
4. **Address feedback:** If reviewers request changes, make the edits locally on the same branch, commit them, and run `git push`. The Pull Request will update automatically.
5. **Merge and clean up:** Once approved and all automated checks pass, merge the PR on GitHub and delete the remote feature branch.

---

## 4. Handling Merge Conflicts

If someone else updated `main` while you were working on your branch, GitHub may report a merge conflict. To resolve it locally:

1. Pull the latest changes from `main` into your feature branch:
   ```bash
   git checkout feature/your-feature-name
   git pull origin main
   ```
2. Open the conflicted files in your editor. Look for the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) and edit the code to keep the desired changes.
3. Stage, commit, and push the resolved files:
   ```bash
   git add .
   git commit -m "Resolve merge conflicts with main"
   git push
   ```

---

## 5. Keeping Your Local Workspace Clean

After your Pull Request is merged on GitHub, switch back to `main`, pull the updated code, and delete your old local branch:

```bash
git checkout main
git pull origin main
git branch -d feature/your-feature-name
```

---

## Best Practices Summary

* **Keep PRs small and focused:** Smaller Pull Requests are easier and faster for teammates to review.
* **Pull frequently:** Run `git pull origin main` regularly to minimize merge conflicts.
* **Write meaningful commit messages:** Describe the intent of the change (e.g., `"Fix null pointer in data parser"` rather than `"fixed stuff"`).
* **Never commit secrets:** Keep API keys and credentials in a local `.env` file excluded by `.gitignore`.