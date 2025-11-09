@echo off
echo Installing GitHub CLI and Copilot Extension
echo ==========================================

echo Checking if winget is available...
where winget >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: winget is not available. Please install it or download GitHub CLI manually from https://cli.github.com/
    pause
    exit /b 1
)

echo Installing GitHub CLI...
winget install --id GitHub.cli -e --source winget

echo Refreshing environment variables...
call refreshenv 2>nul
if errorlevel 1 (
    echo Please restart your command prompt or terminal to refresh environment variables
)

echo Checking if gh is available...
where gh >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: gh command not found. Please restart your terminal and run this script again.
    pause
    exit /b 1
)

echo Installing GitHub Copilot CLI extension...
gh extension install github/gh-copilot

echo Setup complete!
echo ===============
echo To use GitHub Copilot CLI, you first need to authenticate:
echo.
echo Run: gh auth login
echo.
echo Then follow the prompts to authenticate with your GitHub account.
echo.
echo After authentication, try these commands:
echo.
echo  gh copilot suggest "create a new react app"
echo  gh copilot explain "npm install --save-dev webpack"
echo  gh copilot run "list all files in current directory sorted by modification date"
echo.
echo For inline code suggestions in Cursor:
echo 1. Open Cursor
echo 2. Go to Extensions ^(Ctrl+Shift+X^)
echo 3. Search for and install "GitHub Copilot" and "GitHub Copilot Chat"
echo 4. Sign in with your GitHub account when prompted
echo.
pause