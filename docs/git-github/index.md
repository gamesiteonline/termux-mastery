# Git and GitHub

## Installation
```bash
pkg install git
```

## Basic Configuration
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Initializing a Repository
```bash
# Create a new folder and init git
mkdir myproject
cd myproject
git init
```

## Cloning a Repository
```bash
git clone https://github.com/username/repo.git
```

## Common Workflow
```bash
# Stage changes
git add <file>

# Commit changes
git commit -m "Descriptive commit message"

# Check status
git status

# View commit history
git log --oneline

# Push to remote (GitHub)
git push origin main

# Pull from remote
git pull origin main

# Create a branch
git branch new-feature

# Switch branch
git checkout new-feature

# Merge branch
git merge new-feature
```

## GitHub Specifics
- Create a new repository on [GitHub.com](https://github.com).
- Follow the instructions to push an existing local repository.
- Use `git remote add origin <url>` to set the upstream.
- Enable [GitHub Pages](https://pages.github.com/) for static sites if desired.

## Tips
- Use `git diff` to see unstaged changes.
- Use `git stash` to temporarily save uncommitted work.
- Sign commits with GPG if desired: `git commit -S -m "message"`.

## Android Compatibility
All commands work directly in Termux; no special permissions are needed for basic version control.

## References
- [Pro Git book (free)](https://git-scm.com/book/en/v2)
- [GitHub Help](https://help.github.com)
