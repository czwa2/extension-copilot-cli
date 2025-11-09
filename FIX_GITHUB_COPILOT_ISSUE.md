# Fixing GitHub Copilot Extension Issues in Cursor

## Problem
You're unable to find "GitHub Copilot" and "GitHub Copilot Chat" extensions in Cursor's extension marketplace.

## Solution

### Step 1: Authenticate with GitHub CLI

First, you need to authenticate with GitHub CLI:

1. Open your terminal
2. Run the following command:
   ```bash
   gh auth login
   ```

3. Follow the prompts:
   - Choose GitHub.com
   - Choose HTTPS or SSH (HTTPS is recommended for beginners)
   - Authenticate with a web browser
   - Copy the one-time code and paste it in the browser window that opens
   - Authorize the GitHub CLI app

### Step 2: Install GitHub Copilot CLI Extension

After authenticating, install the Copilot extension:

```bash
gh extension install github/gh-copilot
```

### Step 3: Verify Installation

Check that the extension is installed:

```bash
gh extension list
```

You should see `github/gh-copilot` in the list.

### Step 4: Test GitHub Copilot CLI

Try one of the Copilot commands:

```bash
gh copilot suggest "list all files in current directory"
```

### Step 5: Install GitHub Copilot in Cursor

Now that the CLI is working, let's install the VS Code extensions in Cursor:

1. Open Cursor
2. Press `Ctrl+Shift+X` to open the Extensions panel
3. In the search box, enter this exact text (including the quotes):
   ```
   @id:github.copilot,github.copilot-chat
   ```
   
4. You should now see:
   - GitHub Copilot
   - GitHub Copilot Chat

5. Click "Install" for both extensions

### Step 6: Authenticate GitHub Copilot in Cursor

1. After installing, you'll see a GitHub Copilot icon in the sidebar
2. Click on it and follow the authentication flow
3. Alternatively, press `Ctrl+Shift+P` and search for "GitHub Copilot: Sign In"
4. Follow the same authentication process as with the CLI

### Alternative Method: Manual Extension Installation

If you still can't find the extensions in Cursor:

1. Visit the following URLs in your browser:
   - GitHub Copilot: https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
   - GitHub Copilot Chat: https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat

2. Click on the "Download Extension" button for each

3. In Cursor:
   - Press `Ctrl+Shift+X` to open Extensions
   - Click the three dots menu (⋯) in the top right
   - Select "Install from VSIX..."
   - Choose the downloaded .vsix files

### Troubleshooting

#### Issue: "GitHub Copilot: Unauthorized" or similar authentication errors

Solution:
1. Re-authenticate with:
   ```bash
   gh auth logout
   gh auth login
   ```

2. In Cursor:
   - Press `Ctrl+Shift+P`
   - Search for "GitHub Copilot: Reset Login"
   - Try signing in again

#### Issue: Extensions are installed but not working

Solution:
1. Restart Cursor completely
2. Check that you have an active GitHub Copilot subscription
3. Check that your GitHub account has access to Copilot

#### Issue: CLI commands not working

Solution:
1. Make sure you're authenticated:
   ```bash
   gh auth status
   ```

2. Reinstall the extension:
   ```bash
   gh extension remove github/gh-copilot
   gh extension install github/gh-copilot
   ```

### Useful GitHub Copilot CLI Commands

Once everything is working, try these commands:

1. Get command suggestions:
   ```bash
   gh copilot suggest "create a new python virtual environment"
   ```

2. Explain a command:
   ```bash
   gh copilot explain "git rebase -i HEAD~3"
   ```

3. Run a command directly:
   ```bash
   gh copilot run "find all json files in current directory"
   ```

### Additional Resources

- GitHub Copilot Documentation: https://docs.github.com/en/copilot
- GitHub CLI Documentation: https://cli.github.com/manual/
- GitHub Copilot in VS Code: https://docs.github.com/en/copilot/using-github-copilot/getting-started-with-github-copilot-in-visual-studio-code