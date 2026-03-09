# 🤖 Discord Contribution Tracker Bot

A production-ready Discord bot that automatically tracks team contributions for cybersecurity projects with GitHub integration.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Discord.py](https://img.shields.io/badge/discord.py-2.3.2-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

### 🎯 Core Features

- **GitHub Integration:** Automatically analyzes commits and files
- **Point System:** Awards points based on contribution type
- **Leaderboard:** Real-time team rankings
- **Slash Commands:** Modern Discord command interface
- **Auto-Scanning:** Scans repository every 12 hours
- **Notifications:** Automatic Discord updates for new contributions
- **Gamification:** Random contribution challenges

### 📊 Tracking Capabilities

- Total commits per user
- Files added/modified
- Security-related contributions (bonus points)
- Bug fixes and documentation
- Repository statistics

### 🎮 Discord Commands

| Command | Description |
|---------|-------------|
| `/leaderboard` | Display team contribution rankings |
| `/points` | View your personal statistics |
| `/progress` | Show repository progress |
| `/challenge` | Get a random contribution task |
| `/scan` | Force repository scan |
| `/link` | Link Discord to GitHub username |

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Bot

Create a `.env` file:

```env
DISCORD_TOKEN=your_discord_bot_token
GITHUB_REPO=https://github.com/username/repo
DISCORD_CHANNEL_ID=your_channel_id
```

### 3. Run Bot

```bash
python main.py
```

📖 **Full setup instructions:** See [SETUP_GUIDE.md](SETUP_GUIDE.md)

## 📁 Project Structure

```
discord-contribution-bot/
├── commands/           # Discord slash commands
│   ├── leaderboard.py
│   ├── progress.py
│   ├── points.py
│   ├── challenge.py
│   ├── scan.py
│   └── link.py
├── analyzer/          # GitHub analysis logic
│   └── github_analyzer.py
├── database/          # SQLite database
│   └── db.py
├── scheduler/         # Auto-scanning tasks
│   └── auto_scan.py
├── utils/            # Helper functions
│   └── helpers.py
├── main.py           # Bot entry point
├── requirements.txt  # Dependencies
└── SETUP_GUIDE.md   # Detailed setup guide
```

## 🎯 Point System

Points are automatically awarded based on contribution type:

- **Commit:** +5 points
- **New file:** +10 points
- **Bug fix:** +6 points
- **Documentation:** +3 points
- **Security module:** +12 points

### Security Keywords

Files containing these keywords receive bonus points:
- security, auth, encryption, secret
- scanner, vulnerability, exploit
- malware, forensic, intrusion

## 🔧 Requirements

- Python 3.11+
- discord.py 2.3.2
- GitPython 3.1.40
- python-dotenv 1.0.0
- SQLite3 (included with Python)

## 📖 Documentation

- **[Setup Guide](SETUP_GUIDE.md)** - Complete installation and configuration
- **[Commands Reference](#-discord-commands)** - All available commands
- **[Troubleshooting](SETUP_GUIDE.md#-troubleshooting)** - Common issues and solutions

## 🌟 Use Cases

Perfect for:

- **Cybersecurity Teams:** Track security module contributions
- **Student Projects:** Gamify team collaboration
- **Open Source:** Recognize contributor efforts
- **Hackathons:** Real-time contribution tracking
- **Research Groups:** Monitor project progress

## 🔐 Security

- Environment variables for sensitive data
- Optional GitHub token support
- No hardcoded credentials
- SQLite database with local storage

## 🛠️ Customization

### Modify Point Values

Edit `analyzer/github_analyzer.py`:

```python
def calculate_commit_points(self, commit_data: Dict) -> int:
    points = 5  # Customize base points
    # Add your custom logic
    return points
```

### Change Scan Interval

Edit `scheduler/auto_scan.py`:

```python
self.scan_interval = 6 * 60 * 60  # 6 hours
```

### Add Custom Commands

Create a new file in `commands/` and register it in `main.py`.

## 🤝 Contributing

This bot is designed for cybersecurity teams but can be adapted for any project. Feel free to:

- Report bugs
- Suggest features
- Submit pull requests
- Share improvements

## 📝 License

MIT License - feel free to use and modify for your projects.

## 🆘 Support

Having issues? Check the [Troubleshooting Guide](SETUP_GUIDE.md#-troubleshooting) or review:

- Discord bot permissions
- GitHub repository access
- Environment variable configuration
- Python dependencies

## 🎓 Perfect For

- College cybersecurity projects
- Team collaboration tracking
- Contribution gamification
- Project progress monitoring
- Team leaderboards and motivation

## 🌐 Deployment

Deploy to:

- Local machine (development)
- Raspberry Pi (24/7 hosting)
- Cloud services (Heroku, Railway, AWS)
- Linux server (systemd service)

See [deployment options](SETUP_GUIDE.md#-deployment-options) for details.

## 📊 Example Usage

```
User: /link naveen
Bot: ✅ Successfully linked to GitHub username: naveen

User: /scan
Bot: 🔍 Starting repository scan...
     ✅ Scan complete! Processed 15 commits, awarded 85 points

User: /leaderboard
Bot: 🏆 Team Leaderboard
     🥇 Naveen — 85 pts (15 commits, 8 files)
     🥈 Rahul — 60 pts (12 commits, 5 files)
     🥉 Karthik — 45 pts (9 commits, 3 files)
```

---

**Built for cybersecurity teams. Powered by Python and Discord.** 🚀
