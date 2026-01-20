# GitHub Setup Guide

Your code is committed and ready to push to GitHub! Follow these steps:

## Step 1: Create a GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right → "New repository"
3. Repository name: `satya-ai-validator` (or your preferred name)
4. Description: "AI-powered fake news verification system with React frontend and FastAPI backend"
5. Choose **Public** or **Private**
6. **DO NOT** initialize with README, .gitignore, or license (we already have these)
7. Click "Create repository"

## Step 2: Add Remote and Push

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add the remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/satya-ai-validator.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Alternative: Using SSH

If you prefer SSH:

```bash
git remote add origin git@github.com:YOUR_USERNAME/satya-ai-validator.git
git branch -M main
git push -u origin main
```

## Step 3: Verify

Visit your repository on GitHub to confirm all files are uploaded.

## Future Updates

After making changes:

```bash
git add .
git commit -m "Your commit message"
git push
```

## Troubleshooting

### Authentication Issues
If you get authentication errors, you may need to:
- Use a Personal Access Token instead of password
- Set up SSH keys
- Use GitHub CLI

### Branch Name
If your default branch is `master` instead of `main`:
```bash
git branch -M main
git push -u origin main
```
