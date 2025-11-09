# PowerShell script to set up GitHub Copilot
Write-Host "GitHub Copilot Setup Script" -ForegroundColor Green
Write-Host "==========================" -ForegroundColor Green
Write-Host ""

# Check if GitHub CLI is installed
try {
    $ghVersion = gh --version
    Write-Host "✓ GitHub CLI is installed:" -ForegroundColor Green
    Write-Host $ghVersion -ForegroundColor Gray
    Write-Host ""
} catch {
    Write-Host "✗ GitHub CLI is not installed." -ForegroundColor Red
    Write-Host "Please install it from: https://cli.github.com/" -ForegroundColor Yellow
    Write-Host "Or using winget: winget install GitHub.cli" -ForegroundColor Yellow
    exit 1
}

# Check authentication status
try {
    $authStatus = gh auth status 2>&1
    if ($authStatus -like "*not logged*") {
        Write-Host "⚠ GitHub CLI is not authenticated." -ForegroundColor Yellow
        Write-Host "Launching authentication process..." -ForegroundColor Cyan
        Write-Host ""
        gh auth login
    } else {
        Write-Host "✓ GitHub CLI is authenticated." -ForegroundColor Green
    }
} catch {
    Write-Host "⚠ Could not check authentication status." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Checking GitHub Copilot CLI extension..." -ForegroundColor Cyan

# Check if Copilot extension is installed
$extensions = gh extension list 2>$null
if ($extensions -like "*copilot*") {
    Write-Host "✓ GitHub Copilot CLI extension is installed." -ForegroundColor Green
} else {
    Write-Host "⚠ GitHub Copilot CLI extension is not installed." -ForegroundColor Yellow
    $installChoice = Read-Host "Do you want to install it now? (y/n)"
    if ($installChoice -eq 'y' -or $installChoice -eq 'Y') {
        Write-Host "Installing GitHub Copilot CLI extension..." -ForegroundColor Cyan
        gh extension install github/gh-copilot
        if ($?) {
            Write-Host "✓ GitHub Copilot CLI extension installed successfully!" -ForegroundColor Green
        } else {
            Write-Host "✗ Failed to install GitHub Copilot CLI extension." -ForegroundColor Red
        }
    }
}

Write-Host ""
Write-Host "Testing Copilot functionality..." -ForegroundColor Cyan
try {
    $testResult = gh copilot suggest "list files in directory" --limit 1 2>$null
    if ($testResult) {
        Write-Host "✓ GitHub Copilot CLI is working correctly!" -ForegroundColor Green
    } else {
        Write-Host "⚠ Unable to verify Copilot functionality." -ForegroundColor Yellow
    }
} catch {
    Write-Host "⚠ Unable to test Copilot functionality." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Open Cursor" -ForegroundColor White
Write-Host "2. Press Ctrl+Shift+X to open Extensions" -ForegroundColor White
Write-Host "3. Search for 'GitHub Copilot' and install both extensions" -ForegroundColor White
Write-Host "4. Authenticate when prompted" -ForegroundColor White
Write-Host ""
Write-Host "Setup script completed!" -ForegroundColor Green