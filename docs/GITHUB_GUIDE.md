# Publish This Project on GitHub

## Before publishing

1. Create or sign in to your GitHub account at https://github.com.
2. Check the project for private information. Do not publish real customer data, passwords, API keys or confidential files.
3. Update the author section in `README.md`.
4. Keep `.venv/`, Python cache files and local secrets out of Git. The provided `.gitignore` handles common generated files.

## Option A: Publish using Terminal (recommended)

Open Terminal and move into the extracted project folder:

```bash
cd path/to/customer_churn_prediction
```

Initialize Git and make the first commit:

```bash
git init
git add .
git status
git commit -m "Initial commit: customer churn prediction project"
```

Create a new **empty** repository on GitHub:
- Repository name: `customer-churn-prediction`
- Choose Public if this is intended as a public portfolio/college project, or Private if required.
- Do not select options to add a README, `.gitignore` or license because these already exist in this project.

GitHub will show commands for connecting your local repository. Use the HTTPS URL for your new repository:

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/customer-churn-prediction.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username. GitHub may ask you to authenticate in your browser. Do not put your password or access token directly into the command.

## Option B: GitHub website only

1. Extract the ZIP file on your computer.
2. Open https://github.com/new.
3. Enter repository name `customer-churn-prediction`.
4. Select visibility and create the repository.
5. Open the new repository and choose **Add file → Upload files**.
6. Upload the extracted project files and folders (not the ZIP itself).
7. Commit the upload.

For a project with folders, Terminal is usually more reliable.

## Useful Git commands

```bash
git status
git add .
git commit -m "Describe your changes"
git push
git pull
```

## If Git says your identity is unknown

Set the name and email you want associated with your commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "YOUR-GITHUB-EMAIL"
```

Then retry the commit.

## If `remote origin already exists`

Check the current remote:

```bash
git remote -v
```

Update it with your repository URL:

```bash
git remote set-url origin https://github.com/YOUR-USERNAME/customer-churn-prediction.git
```

## Add the GitHub link to your college submission

After pushing, copy the repository URL from your browser. You can include it in your report or submission form.

## Common mistake

Do not upload your virtual environment (`.venv`). It is large, operating-system-specific and can be recreated using `pip install -r requirements.txt`.
