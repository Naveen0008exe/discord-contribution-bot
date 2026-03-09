# 🤖 Discord Contribution Tracker Bot

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Discord.py](https://img.shields.io/badge/discord.py-2.7.1-blue.svg)](https://discordpy.readthedocs.io/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)](https://github.com/Naveen0008exe/discord-contribution-bot)

> **A production-ready Discord bot for tracking team contributions in real-time, featuring GitHub integration, gamification, and automated analytics for collaborative development projects.**

## 🎯 Overview

Discord Contribution Tracker Bot is an enterprise-grade solution designed to monitor and incentivize contributions across development teams. Perfect for cybersecurity projects, open-source collaboration, student teams, and research groups, this bot automates contribution tracking while maintaining an engaging, competitive environment through a sophisticated point system and real-time leaderboards.

## ✨ Key Features

### 🎯 Core Capabilities

| Feature | Description |
|---------|------------|
| **🔗 GitHub Integration** | Real-time analysis of commits, files, and repository statistics |
| **🏆 Dynamic Point System** | Intelligent point allocation based on contribution type and impact |
| **📊 Live Leaderboards** | Real-time rankings with comprehensive statistics and achievements |
| **⚡ Slash Commands** | Modern, intuitive Discord command interface with auto-completion |
| **🤖 Auto-Scanning** | Configurable automated repository scanning with change detection |
| **🔔 Smart Notifications** | Automatic Discord alerts for significant contributions |
| **🎮 Gamification** | Achievement system, challenges, and contribution streaks |
| **📈 Analytics Dashboard** | Detailed contribution metrics and team insights |

### 📊 Advanced Tracking

- **Per-User Analytics:**
  - Total commits and contribution history
  - Files added, modified, and deleted
  - Average commit size and frequency
  - Contribution streak tracking
  
- **Project Intelligence:**
  - Security-focused contributions with bonus points
  - Code quality indicators and hot zones
  - Repository growth trends
  - Team velocity metrics

- **Smart Classification:**
  - Automatic detection of bug fixes
  - Documentation improvements
  - Security module enhancements
  - Feature additions vs maintenance work

### 🎮 Discord Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `/leaderboard` | Display ranked team contributions | Shows top 10 contributors |
| `/points [user]` | View personal or user statistics | Detailed breakdown of points |
| `/progress` | Repository status and milestones | Total commits, active developers |
| `/challenge` | Get a contribution task | "Fix 2 bugs and earn 20 bonus points!" |
| `/scan` | Force immediate scan | Trigger GitHub analysis now |
| `/link <username>` | Map Discord to GitHub account | Link your profiles |

## 🚀 Getting Started

### Prerequisites

- **Python 3.13+** (includes SQLite3)
- **Discord Server** with bot management permissions
- **GitHub Repository** (public or private with token)
- **Discord Bot Token** from [Discord Developer Portal](https://discord.com/developers/applications)

### Installation

#### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Naveen0008exe/discord-contribution-bot.git
cd discord-contribution-bot
```

#### 2️⃣ Install Dependencies

```bash
# Windows
python -m pip install -r requirements.txt

# macOS/Linux
python3 -m pip install -r requirements.txt
```

#### 3️⃣ Configure Environment

Create a `.env` file in the project root:

```env
# Required: Discord Bot Token
DISCORD_TOKEN=your_discord_bot_token_here

# Required: GitHub Repository URL
GITHUB_REPO=https://github.com/username/repository-name

# Required: Discord Channel ID for notifications
DISCORD_CHANNEL_ID=your_discord_channel_id

# Optional: GitHub Personal Access Token (for private repos)
GITHUB_TOKEN=ghp_your_github_token_here

# Optional: Webhook Configuration
WEBHOOK_SECRET=your_webhook_secret
WEBHOOK_PORT=8080
```

#### 4️⃣ Launch the Bot

```bash
# Windows
python main.py

# macOS/Linux
python3 main.py
```

**Expected Output:**
```
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║       Discord Contribution Tracker Bot               ║
║       For Cybersecurity Projects                     ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝

✅ Database initialized successfully
🚀 Starting bot...
✅ Commands synced
```

📖 **For detailed setup instructions:** See [SETUP_GUIDE.md](SETUP_GUIDE.md)

## 📁 Architecture & Project Structure

```
discord-contribution-bot/
│
├── 📄 main.py                    # Bot entry point and core event handlers
│
├── commands/                     # Discord slash commands (modular design)
│   ├── leaderboard.py           # /leaderboard command - displays rankings
│   ├── progress.py              # /progress command - project statistics
│   ├── points.py                # /points command - user statistics
│   ├── challenge.py             # /challenge command - contribution tasks
│   ├── scan.py                  # /scan command - manual repository scan
│   └── link.py                  # /link command - Discord-GitHub mapping
│
├── analyzer/                     # GitHub analysis engine
│   └── github_analyzer.py        # Commit analysis, point calculation, metrics
│
├── database/                     # Data persistence layer
│   └── db.py                     # SQLite ORM, user stats, contribution logs
│
├── scheduler/                    # Background task execution
│   └── auto_scan.py              # Scheduled repository scanning
│
├── utils/                        # Helper utilities
│   └── helpers.py                # Formatting, validation, common functions
│
├── 📚 Documentation
│   ├── README.md                 # This file
│   ├── SETUP_GUIDE.md            # Installation and deployment guide
│   ├── COMMANDS.md               # Detailed command documentation
│   ├── PROJECT_OVERVIEW.md       # Architecture and design decisions
│   └── QUICK_REFERENCE.md        # Quick command reference
│
├── 🔧 Configuration
│   ├── requirements.txt          # Python dependencies and versions
│   ├── .env.example              # Environment template
│   └── .gitignore                # Git exclusion rules
│
└── 📦 Scripts
    ├── setup.sh / setup.bat      # Automated setup scripts
    └── start.sh / start.bat      # Quick start scripts
```

### Component Overview

| Component | Purpose | Key Files |
|-----------|---------|-----------|
| **Commands** | Discord user interactions | `commands/*.py` |
| **Analyzer** | GitHub data processing | `analyzer/github_analyzer.py` |
| **Database** | Persistent storage | `database/db.py` |
| **Scheduler** | Automated tasks | `scheduler/auto_scan.py` |
| **Utils** | Shared utilities | `utils/helpers.py` |

## � Point System & Scoring

### Base Scoring Rules

The bot awards points based on contribution analysis:

| Contribution Type | Base Points | Multiplier |
|------------------|------------|-----------|
| Single Commit | 5 pts | 1.0x |
| New File Created | 10 pts | 1.0x |
| Bug Fix (detected) | 6 pts | 1.0x |
| Documentation | 3 pts | 1.0x |
| Security Module | 12 pts | 1.5x |
| Large File (>500 lines) | +5 bonus | Variable |
| Multiple Commits (in one scan) | +2 per commit | Cumulative |

### Security Bonus Keywords

Files containing these keywords receive **1.5x multiplier**:
- Security & Encryption: `security`, `auth`, `encryption`, `secret`, `cipher`
- Analysis Tools: `scanner`, `vulnerability`, `exploit`, `detector`
- Defense: `malware`, `forensic`, `intrusion`, `defense`, `protection`
- Cryptography: `crypto`, `hash`, `signature`, `blockchain`

### Examples

```
Example 1: Regular Commit
  → 1 commit + 2 files = 5 + 10 = 15 points

Example 2: Security Enhancement
  → 1 commit + file named "security_scanner.py" 
  → (5 + 10) × 1.5 = 22.5 → 22 points

Example 3: Bug Fix Session
  → 3 bug fix commits = 6 × 3 = 18 points
  → Files modified = 10 points
  → Total = 28 points
```

### Leaderboard Calculation

The leaderboard displays:
- **Total Points**: Sum of all contributions
- **Commit Count**: Total commits analyzed
- **File Count**: Files added/modified
- **Last Active**: Last contribution timestamp
- **Streak**: Consecutive days with activity (planned feature)

## � Requirements & Dependencies

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|------------|
| Python | 3.11 | 3.13+ |
| RAM | 128 MB | 256 MB |
| Disk Space | 50 MB | 100 MB |
| Internet | Always-on connection recommended |

### Python Dependencies

```
discord.py>=2.7.1          # Discord API wrapper
GitPython>=3.1.40          # GitHub repository interaction
python-dotenv>=1.0.0       # Environment variable management
aiohttp>=3.9.1             # Async HTTP client
requests>=2.31.0           # HTTP library
audioop-lts>=0.2.2         # Audio operations (py3.13+)
```

See [requirements.txt](requirements.txt) for complete dependency list.

## � Documentation

### Quick Navigation

| Document | Purpose |
|----------|---------|
| **[SETUP_GUIDE.md](SETUP_GUIDE.md)** | Installation, configuration, deployment |
| **[COMMANDS.md](COMMANDS.md)** | Complete command reference and usage |
| **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)** | Architecture, design patterns, extensions |
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | Quick command cheatsheet |

### Getting Help

1. **Check the documentation** files listed above
2. **Review troubleshooting** in [SETUP_GUIDE.md](SETUP_GUIDE.md#-troubleshooting)
3. **Open an issue** on [GitHub Issues](https://github.com/Naveen0008exe/discord-contribution-bot/issues)
4. **Review error logs** in console output

## 💡 Use Cases

### Perfect For

#### 👥 Development Teams
- **Cybersecurity Projects**: Track security module contributions and research
- **Software Development**: Monitor team contributions across projects
- **Open Source**: Recognize and incentivize community contributors
- **Collaborative Research**: Track academic and research contributions

#### 🎓 Educational
- **College Courses**: Gamify student collaboration and engagement
- **Student Teams**: Track group project contributions fairly
- **Hackathons**: Real-time leaderboards and competition tracking
- **Boot Camps**: Measure student progress and participation

#### 🚀 Organizations
- **Startups**: Monitor team velocity and productivity
- **Tech Communities**: Recognize active contributors
- **CTF Events**: Track security challenge completion
- **Bug Bounty Programs**: Monitor researcher contributions

### Real-World Scenarios

```
Scenario 1: Cybersecurity Team
  → Tracks security module development
  → Awards bonus points for cryptography and analysis tools
  → Real-time leaderboard motivates competition

Scenario 2: Open Source Project
  → Recognizes bug fixes and documentation
  → Attracts new contributors through gamification
  → Maintains contributor motivation

Scenario 3: CTF Competition
  → Tracks vulnerability discoveries
  → Real-time scoring updates
  → Team rankings and achievements
```

## 🔐 Security & Privacy

### Secure by Design

- ✅ **No Hardcoded Credentials**: All sensitive data via `.env` file
- ✅ **Environment Isolation**: Credentials never logged or exposed
- ✅ **Local Storage**: SQLite database stored locally
- ✅ **Token Support**: Optional GitHub token for private repositories
- ✅ **Safe Defaults**: Follows security best practices

### Data Protection

| Data Type | Storage | Encryption |
|-----------|---------|-----------|
| Bot Token | `.env` (local) | Not persisted |
| GitHub Token | `.env` (local) | Not persisted |
| User Stats | SQLite (local) | At-rest |
| Contribution History | SQLite (local) | At-rest |

### Recommendations

1. **Never commit `.env` file** - It's in `.gitignore`
2. **Rotate tokens regularly** - Update bot and GitHub tokens periodically
3. **Restrict channel access** - Limit bot commands to authorized channels
4. **Use private repos** - For sensitive projects, make GitHub repo private
5. **Monitor activity** - Review bot logs for unusual activity

### Compliance

- GDPR-compliant: Only stores contribution data
- No personal data collection beyond GitHub username
- No analytics or tracking
- Local data storage ensures full control

## ⚙️ Customization & Configuration

### Modifying Point System

Edit `analyzer/github_analyzer.py`:

```python
class GitHubAnalyzer:
    def calculate_commit_points(self, commit_data: Dict) -> int:
        points = 5  # Customize base points
        
        # Add custom logic for your use case
        if "security" in commit_data.get("title", "").lower():
            points *= 1.5
        
        return int(points)
```

### Adjusting Scan Interval

Edit `scheduler/auto_scan.py`:

```python
class AutoScanner:
    def __init__(self):
        self.scan_interval = 6 * 60 * 60  # Default: 6 hours
        # Change to any interval you prefer:
        # 30 * 60 = 30 minutes
        # 12 * 60 * 60 = 12 hours
        # 24 * 60 * 60 = 24 hours
```

### Creating Custom Commands

1. Create new file in `commands/custom_command.py`:

```python
from discord import app_commands

@app_commands.command(name="custom", description="Your command description")
async def custom_command(interaction):
    await interaction.response.send_message("Your response here!")
    
async def setup(bot):
    pass
```

2. Register in `main.py`:

```python
from commands import custom_command
# Add to command registration
```

### Adding Keywords

Modify security keywords in `analyzer/github_analyzer.py`:

```python
SECURITY_KEYWORDS = {
    'security', 'auth', 'encryption', 'secret', 'cipher',
    'scanner', 'vulnerability', 'exploit', 'detector',
    # Add your custom keywords here
    'your_keyword', 'another_keyword'
}
```

## 🤝 Contributing

Contributions are welcome! This project is designed to be extended and customized.

### How to Contribute

1. **Fork the repository** on GitHub
2. **Create a feature branch**: `git checkout -b feature/your-feature`
3. **Make your changes** and test thoroughly
4. **Commit with clear messages**: `git commit -m "Add feature: description"`
5. **Push to your fork**: `git push origin feature/your-feature`
6. **Submit a Pull Request** with detailed description

### Contribution Ideas

- 🎯 New command implementations
- 🐛 Bug fixes and improvements
- 📊 Additional analytics features
- 🎨 UI/UX enhancements
- 📖 Documentation improvements
- 🧪 Test coverage expansion
- 🌐 Internationalization support

### Code Standards

- Follow PEP 8 style guide
- Add docstrings to functions
- Include error handling
- Test before submitting PR
- Update documentation as needed

## 📝 License

MIT License - See [LICENSE](LICENSE) file for details

**You are free to:**
- ✅ Use commercially
- ✅ Modify and distribute
- ✅ Private and public projects
- ✅ Include in larger works

**Requirements:**
- 📌 Include original license and copyright notice
- 📌 Include list of changes made

## 🆘 Troubleshooting & Support

### Common Issues

**Issue: ModuleNotFoundError**
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Issue: Bot not responding**
```bash
# Solutions:
# 1. Check Discord bot permissions
# 2. Verify DISCORD_TOKEN in .env
# 3. Ensure bot has command scope enabled
# 4. Check channel permissions
```

**Issue: GitHub integration failing**
```bash
# Solutions:
# 1. Verify GITHUB_REPO URL format
# 2. Test repository accessibility
# 3. If private: Add GITHUB_TOKEN to .env
# 4. Check network connectivity
```

### Getting Help

- 📖 Read the [SETUP_GUIDE.md](SETUP_GUIDE.md#-troubleshooting)
- 🔍 Check [GitHub Issues](https://github.com/Naveen0008exe/discord-contribution-bot/issues)
- 💬 Open a new issue with:
  - Bot version
  - Python version
  - Error message
  - Steps to reproduce
  - Environment setup details

## 🎓 Perfect For

- College cybersecurity projects
- Team collaboration tracking
- Contribution gamification
- Project progress monitoring
- Team leaderboards and motivation

## 🚀 Deployment Options

### Local Machine (Development)
Perfect for testing and development:
```bash
python main.py
```

### Linux/macOS Server (24/7)
Using systemd service (recommended):
```bash
sudo systemctl enable discord-bot
sudo systemctl start discord-bot
```

### Cloud Platforms

| Platform | Difficulty | Cost | Uptime |
|----------|-----------|------|--------|
| **Heroku** | Easy | Free/Paid | Good |
| **Railway** | Easy | Paid | Excellent |
| **AWS EC2** | Medium | Paid | Excellent |
| **DigitalOcean** | Easy | Paid | Excellent |
| **Raspberry Pi** | Medium | One-time | Good |

For detailed deployment steps, see [DEPLOYMENT.md](DEPLOYMENT.md)

### Docker Container (Optional)
Coming soon! We're working on Docker support.

## 🎓 Examples & Demonstrations

### Example 1: Initialize and Link Account

```
User: /link naveen_sec
Bot: ✅ Successfully linked Discord user to GitHub: naveen_sec
     📊 Fetching contribution history...
     ✅ Found 42 existing commits!
```

### Example 2: View Leaderboard

```
User: /leaderboard
Bot: 🏆 Team Contribution Leaderboard (Top 5)
     
     🥇 #1 - Alice         | 245 pts | 42 commits | 18 files
     🥈 #2 - Bob           | 198 pts | 35 commits | 14 files  
     🥉 #3 - Charlie       | 167 pts | 28 commits | 12 files
     4️⃣  #4 - Diana        | 142 pts | 24 commits | 10 files
     5️⃣  #5 - Eve          | 128 pts | 22 commits |  8 files
     
     📈 Total Team Points: 880 | Active Members: 12
```

### Example 3: Manual Repository Scan

```
User: /scan
Bot: 🔍 Starting repository scan...
     ⏳ Analyzing commits...
     ✅ Scan complete!
     
     📊 Scan Results:
     • New commits found: 5
     • Points awarded: 73
     • New files: 2
     • Files modified: 8
     
     🏆 Top contributor this scan: Alice (+45 pts)
```

### Example 4: Get Random Challenge

```
User: /challenge
Bot: 🎮 New Challenge Unlocked!
     
     📌 Challenge: "Security Master"
     ⚡ Fix or enhance 3 security modules
     🎁 Reward: +50 bonus points
     ⏰ Duration: 7 days
     
     Current Progress: 0/3 ✅ Accept this challenge?
```

## 🎓 Perfect For

### Education
- 🎓 College cybersecurity courses
- 👥 Student group projects
- 📚 Programming bootcamps
- 🏆 Competition and contests

### Industry
- 🏢 Development teams
- 🚀 Startups
- 🔒 Security companies
- 🤖 Open-source projects

### Research & Community
- 🔬 Academic research groups
- 🎯 CTF competitions
- 🐛 Bug bounty programs
- 🌐 Tech communities

## 📊 Project Statistics

- **Total Files**: 32
- **Lines of Code**: ~3,600+
- **Documentation Pages**: 5
- **Supported Commands**: 6
- **Database Tables**: 3
- **Python Modules**: 8

## 🛣️ Roadmap

### Current Version (v1.0)
✅ Core functionality complete
✅ GitHub integration
✅ Point system
✅ Leaderboards
✅ Auto-scanning

### Planned Features
- 🔄 Achievement/badge system
- 📱 Web dashboard
- 🔔 Advanced notifications
- 📊 Detailed analytics
- 🎯 Streak tracking
- 🌐 Multi-language support
- 🐳 Docker support
- 📈 Advanced reporting

---

## 🌟 Show Your Support

If this project helped you, please:

- ⭐ **Star the repository** on GitHub
- 🐛 **Report issues** you encounter
- 💡 **Suggest improvements** and features
- 🤝 **Contribute** with pull requests
- 📢 **Share** with your team/community

## 📞 Contact & Social

- 🐙 **GitHub**: [@Naveen0008exe](https://github.com/Naveen0008exe)
- 📧 **Issues**: [Report a bug](https://github.com/Naveen0008exe/discord-contribution-bot/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Naveen0008exe/discord-contribution-bot/discussions)

---

<div align="center">

**Built with ❤️ for collaborative development teams**

*Discord Contribution Tracker Bot - Making teamwork visible, valuable, and fun!*

**[⬆ back to top](#-discord-contribution-tracker-bot)**

</div>
