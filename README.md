# GitHub Copilot CLI Extension Setup

This repository contains scripts and guides to help you set up and use GitHub Copilot CLI in Cursor IDE and other VS Code-based editors.

## What's Included

1. **Setup Scripts**
   - [install_copilot_cli.bat](file:///d:/cursor/install_copilot_cli.bat) - Windows batch script to install GitHub CLI and Copilot extension
   - [setup_copilot.ps1](file:///d:/cursor/setup_copilot.ps1) - PowerShell script to automate Copilot setup and verification

2. **Configuration Files**
   - [.vscode/extensions.json](file:///d:/cursor/.vscode/extensions.json) - Recommended extensions including GitHub Copilot
   - [.vscode/settings.json](file:///d:/cursor/.vscode/settings.json) - Settings to optimize Copilot experience

3. **Guides**
   - [GITHUB_COPILOT_CLI_SETUP.md](file:///d:/cursor/GITHUB_COPILOT_CLI_SETUP.md) - Comprehensive guide to setting up GitHub Copilot CLI
   - [FIX_GITHUB_COPILOT_ISSUE.md](file:///d:/cursor/FIX_GITHUB_COPILOT_ISSUE.md) - Troubleshooting guide for common Copilot issues

4. **Demo Files**
   - [copilot_demo.py](file:///d:/cursor/copilot_demo.py) - Sample Python file showing areas where Copilot can assist

## Prerequisites

- GitHub account with Copilot subscription
- Cursor IDE (or any VS Code-based editor)
- Windows OS (scripts are designed for Windows, but principles apply to other OS)

## Installation

### Option 1: Automated Installation (Windows)

Run the batch script to automatically install GitHub CLI and the Copilot extension:

```cmd
install_copilot_cli.bat
```

### Option 2: Manual Installation

1. Install [GitHub CLI](https://cli.github.com/)
2. Install the Copilot extension:
   ```bash
   gh extension install github/gh-copilot
   ```

## Setup Instructions

1. Run the setup script:
   ```powershell
   .\setup_copilot.ps1
   ```
   
2. Install the GitHub Copilot extensions in Cursor:
   - Open Cursor
   - Press `Ctrl+Shift+X` to open Extensions
   - Search for "GitHub Copilot" and install both:
     - GitHub Copilot
     - GitHub Copilot Chat

3. Authenticate with your GitHub account when prompted

## Using GitHub Copilot CLI

After installation, you can use these commands in your terminal:

- `gh copilot suggest "command description"` - Get command suggestions
- `gh copilot explain "command"` - Get explanation of a command
- `gh copilot run "task description"` - Execute a task directly

Example:
```bash
gh copilot suggest "create a new react app"
gh copilot explain "git rebase -i HEAD~3"
gh copilot run "list all json files in current directory"
```

## Troubleshooting

See [FIX_GITHUB_COPILOT_ISSUE.md](file:///d:/cursor/FIX_GITHUB_COPILOT_ISSUE.md) for common issues and solutions.

## Repository Structure

```
├── .vscode/
│   ├── extensions.json       # Recommended extensions
│   └── settings.json         # Copilot settings
├── install_copilot_cli.bat   # Windows installation script
├── setup_copilot.ps1         # PowerShell setup script
├── README.md                 # This file
├── GITHUB_COPILOT_CLI_SETUP.md  # Setup guide
├── FIX_GITHUB_COPILOT_ISSUE.md  # Troubleshooting guide
└── copilot_demo.py           # Copilot demo file
```

## Contributing

Feel free to submit issues or pull requests to improve these scripts and guides.

## License

This project is open source and available under the MIT License.