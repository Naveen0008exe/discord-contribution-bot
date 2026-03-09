# Discord Contribution Tracker Bot - Setup Guide

A complete Discord bot for tracking team contributions in cybersecurity projects with automatic GitHub integration.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Discord Bot Setup](#discord-bot-setup)
4. [Configuration](#configuration)
5. [Running the Bot](#running-the-bot)
6. [Usage](#usage)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 Prerequisites

Before you begin, ensure you have:

- **Python 3.11 or higher** installed
- **Git** installed
- A **Discord account**
- A **GitHub repository** (public or private)
- Basic command line knowledge

### Check Python Version

```bash
python --version
# or
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

---

## 📦 Installation

### Step 1: Download the Bot

```bash
# Clone or download this repository
cd discord-contribution-bot
```

### Step 2: Install Dependencies

#### On Linux/macOS:

```bash
python3 -m pip install -r requirements.txt
```

#### On Windows:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
python -c "import discord; print('discord.py installed:', discord.__version__)"
```

---

## 🤖 Discord Bot Setup

### Step 1: Create a Discord Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **"New Application"**
3. Enter a name (e.g., "Contribution Tracker")
4. Click **"Create"**

### Step 2: Create a Bot User

1. In your application, click **"Bot"** in the left sidebar
2. Click **"Add Bot"**
3. Confirm by clicking **"Yes, do it!"**
4. **Important:** Under "Privileged Gateway Intents", enable:
   - ✅ MESSAGE CONTENT INTENT
   - ✅ SERVER MEMBERS INTENT

### Step 3: Get Your Bot Token

1. In the Bot section, click **"Reset Token"**
2. Click **"Copy"** to copy your token
3. **⚠️ KEEP THIS SECRET!** Never share this token publicly

### Step 4: Generate Invite Link

1. Click **"OAuth2"** → **"URL Generator"** in the left sidebar
2. Under **SCOPES**, select:
   - ✅ `bot`
   - ✅ `applications.commands`
3. Under **BOT PERMISSIONS**, select:
   - ✅ Send Messages
   - ✅ Embed Links
   - ✅ Read Message History
   - ✅ Use Slash Commands
   - ✅ View Channels
4. Copy the generated URL at the bottom
5. Paste it in your browser and invite the bot to your server

---

## ⚙️ Configuration

### Step 1: Create .env File

Copy the example environment file:

```bash
cp .env.example .env
```

### Step 2: Edit .env File

Open `.env` in a text editor and configure:

```env
# Required: Your Discord bot token
DISCORD_TOKEN=your_discord_bot_token_here

# Required: Your GitHub repository URL
GITHUB_REPO=https://github.com/username/repository

# Optional but recommended: Discord channel ID for notifications
DISCORD_CHANNEL_ID=123456789012345678

# Optional: GitHub token for private repositories
# GITHUB_TOKEN=ghp_your_github_token_here
```

### Step 3: Get Discord Channel ID

To enable automatic notifications:

1. In Discord, enable **Developer Mode**:
   - Settings → Advanced → Developer Mode (toggle on)
2. Right-click on your desired channel
3. Click **"Copy Channel ID"**
4. Paste it in `.env` as `DISCORD_CHANNEL_ID`

### Step 4: (Optional) GitHub Personal Access Token

For **private repositories** only:

1. Go to [GitHub Settings → Developer settings → Personal access tokens](https://github.com/settings/tokens)
2. Click **"Generate new token (classic)"**
3. Give it a name and select scopes:
   - ✅ `repo` (Full control of private repositories)
4. Click **"Generate token"**
5. Copy the token and add it to `.env` as `GITHUB_TOKEN`

---

## 🚀 Running the Bot

### Start the Bot

#### On Linux/macOS:

```bash
python3 main.py
```

#### On Windows:

```bash
python main.py
```

### Expected Output

```
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║       Discord Contribution Tracker Bot               ║
    ║       For Cybersecurity Projects                     ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝

✅ Database initialized successfully
🔧 Setting up bot...
📦 GitHub repository configured: https://github.com/username/repo
✅ Commands synced

==================================================
✅ Bot is ready!
👤 Logged in as: ContributionBot (ID: 123456789)
🌐 Connected to 1 server(s)
==================================================

🤖 Auto-scanner initialized
🤖 Auto-scanner started (scanning every 12 hours)
```

### Keep the Bot Running

The bot must stay running to work. Options:

1. **Terminal:** Keep the terminal window open
2. **Background:** Use `screen` or `tmux` (Linux/macOS)
3. **Service:** Set up as a systemd service (Linux)
4. **Cloud:** Deploy to a cloud service (see Deployment section below)

---

## 📖 Usage

### Commands

Once the bot is running, use these slash commands in Discord:

| Command | Description | Example |
|---------|-------------|---------|
| `/leaderboard` | Show team contribution rankings | `/leaderboard` |
| `/points` | Show your contribution stats | `/points` |
| `/progress` | Show repository statistics | `/progress` |
| `/challenge` | Get a random contribution task | `/challenge` |
| `/scan` | Force repository scan and update points | `/scan` |
| `/link` | Link Discord account to GitHub username | `/link naveen` |

### Workflow

1. **Link GitHub Account:**
   ```
   /link your_github_username
   ```

2. **Scan Repository:**
   ```
   /scan
   ```
   This will analyze all commits and award points.

3. **Check Your Points:**
   ```
   /points
   ```

4. **View Leaderboard:**
   ```
   /leaderboard
   ```

### Point System

Points are automatically awarded based on:

- **Commit:** +5 points
- **New file:** +10 points
- **Bug fix:** +6 points (keywords: fix, bug, patch)
- **Documentation:** +3 points (keywords: doc, readme)
- **Security files:** +12 points (keywords: security, auth, encryption, etc.)

### Automatic Features

- **Auto-scan:** Repository is scanned every 12 hours
- **Notifications:** New commits are posted to configured channel
- **Leaderboard updates:** Weekly leaderboard messages

---

## 🔧 Troubleshooting

### Bot Not Responding to Commands

**Problem:** Bot is online but commands don't work

**Solution:**
1. Ensure bot has proper permissions
2. Try kicking and re-inviting the bot
3. Check if commands are synced (restart the bot)

### "Invalid Token" Error

**Problem:** `discord.LoginFailure: Improper token has been passed`

**Solution:**
1. Verify `DISCORD_TOKEN` in `.env` is correct
2. Regenerate token in Discord Developer Portal
3. Ensure no extra spaces or quotes in `.env`

### Git Clone/Pull Errors

**Problem:** Cannot access repository

**Solution:**
1. Verify `GITHUB_REPO` URL is correct
2. For private repos, set `GITHUB_TOKEN`
3. Check your internet connection
4. Ensure Git is installed: `git --version`

### Permission Errors (Database)

**Problem:** `sqlite3.OperationalError: unable to open database file`

**Solution:**
1. Ensure you have write permissions in the directory
2. Check if `contributions.db` is locked by another process
3. Try deleting `contributions.db` and restarting

### Module Not Found Errors

**Problem:** `ModuleNotFoundError: No module named 'discord'`

**Solution:**
```bash
pip install -r requirements.txt --force-reinstall
```

### Bot Shows as Offline

**Problem:** Bot appears offline in Discord

**Solution:**
1. Check if `main.py` is still running
2. Verify your internet connection
3. Check Discord API status: [discordstatus.com](https://discordstatus.com)

---

## 🌐 Deployment Options

### Option 1: Local Machine

Keep the bot running on your computer:

```bash
# Linux/macOS - Use screen
screen -S discordbot
python3 main.py
# Detach: Ctrl+A, then D
# Reattach: screen -r discordbot
```

### Option 2: Raspberry Pi

Perfect for 24/7 operation:

1. Install dependencies on Pi
2. Create a systemd service
3. Enable service on boot

### Option 3: Cloud Services

Deploy to cloud platforms:

- **Heroku** (Free tier available)
- **Railway** (Free tier available)
- **DigitalOcean** (Paid)
- **AWS EC2** (Free tier available)

### Option 4: Systemd Service (Linux)

Create `/etc/systemd/system/contribution-bot.service`:

```ini
[Unit]
Description=Discord Contribution Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/discord-contribution-bot
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable contribution-bot
sudo systemctl start contribution-bot
sudo systemctl status contribution-bot
```

---

## 📊 Advanced Configuration

### Webhook Support (Optional)

For real-time GitHub updates:

1. In your GitHub repository: Settings → Webhooks → Add webhook
2. Payload URL: `http://your-server:8080/webhook`
3. Content type: `application/json`
4. Secret: Set in `.env` as `WEBHOOK_SECRET`
5. Events: Select "Just the push event"

### Custom Point Values

Edit `analyzer/github_analyzer.py` to customize the `calculate_commit_points()` function.

### Scan Interval

Edit `scheduler/auto_scan.py` to change the scan interval:

```python
self.scan_interval = 12 * 60 * 60  # Change this value (in seconds)
```

---

## 📝 Support

For issues or questions:

1. Check this guide thoroughly
2. Review error messages in the console
3. Ensure all configuration is correct
4. Verify Discord and GitHub credentials

---

## 🎉 You're All Set!

Your Discord Contribution Tracker Bot is now ready to track your team's cybersecurity project contributions!

**Happy coding! 🚀**
