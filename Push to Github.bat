@echo off
cd /d C:\Users\bston\Dropbox\AllianzUT

:: Pull latest from GitHub (rebase keeps local commits on top)
git pull origin main --rebase

:: Stage all changes (respects .gitignore, so data/ is excluded)
git add .

:: Commit staged changes
git commit -m "Updates"

:: Force push local to GitHub (local always wins)
git push origin main --force

pause