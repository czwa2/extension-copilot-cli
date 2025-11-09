# Setting up GitHub Copilot CLI in Cursor

## Prerequisites

1. A GitHub account with GitHub Copilot subscription
2. Cursor IDE (already installed)
3. Node.js and npm (for installing the GitHub Copilot CLI)

## Installation Steps

### 1. Install GitHub Copilot Extension in Cursor

1. Open Cursor
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "GitHub Copilot"
4. Install both:
   - GitHub Copilot (provides AI-assisted coding suggestions)
   - GitHub Copilot Chat (allows chat with Copilot)

### 2. Configure GitHub Copilot

1. After installation, you'll need to sign in to GitHub:
   - Press `Ctrl+Shift+P` to open the command palette
   - Type "Copilot" and select "GitHub Copilot: Sign In"
   - Follow the authentication flow in your browser
   - Copy the displayed code and paste it in the input box in Cursor

### 3. Install GitHub Copilot CLI

GitHub Copilot CLI consists of three commands that can be used in your terminal:
- `gh copilot explain` - Explain shell commands
- `gh copilot suggest` - Suggest shell commands
- `gh copilot run` - Run shell commands directly

To install the GitHub Copilot CLI extension:

1. First, make sure you have GitHub CLI (`gh`) installed:
   - Download from: https://cli.github.com/
   - Or install via package manager:
     - Windows: `winget install gh`
     - macOS: `brew install gh`
     - Linux: See https://github.com/cli/cli/blob/trunk/docs/install_linux.md

2. Install the Copilot extension for GitHub CLI:
   ```bash
   gh extension install github/gh-copilot
   ```

### 4. Using GitHub Copilot CLI

After installation, you can use the following commands:

#### Suggest Commands
```bash
gh copilot suggest "create a new react app"
```

#### Explain Commands
```bash
gh copilot explain "npm install --save-dev webpack"
```

#### Run Commands Directly
```bash
gh copilot run "list all files in current directory sorted by modification date"
```

### 5. Configure Cursor Settings for Copilot

Add the following to your VS Code/Cursor settings.json file to customize Copilot behavior:

```json
{
    "github.copilot.enable": {
        "*": true,
        "yaml": true,
        "plaintext": false,
        "markdown": true
    },
    "github.copilot.editor.enableAutoCompletions": true
}
```

## Tips for Using GitHub Copilot in Cursor

1. **Inline Suggestions**: As you type code, Copilot will offer suggestions. Press `Tab` to accept them.

2. **Chat with Copilot**: Use `Ctrl+Shift+I` to open the Copilot chat window where you can ask coding questions.

3. **Terminal Integration**: With the CLI installed, you can ask Copilot to help with terminal commands directly.

4. **Customize Suggestions**: You can disable/enable Copilot for specific file types in settings.

## Troubleshooting

1. If Copilot doesn't seem to work:
   - Check that you've authenticated with your GitHub account
   - Make sure you have an active Copilot subscription
   - Try restarting Cursor

2. If CLI commands aren't recognized:
   - Ensure `gh` is installed and in your PATH
   - Verify the extension is installed with `gh extension list`

3. For performance issues:
   - You can temporarily disable Copilot with `Ctrl+Shift+P` > "GitHub Copilot: Toggle Enable/Disable"

## Additional Resources

- Official GitHub Copilot Documentation: https://docs.github.com/en/copilot
- GitHub CLI Documentation: https://cli.github.com/manual/
- Copilot CLI Announcement: https://github.blog/2023-11-08-github-copilot-cli-announcement/