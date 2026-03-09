# Discord Bot Commands Reference

Complete guide to all available Discord slash commands.

---

## 📋 Command List

- [/leaderboard](#leaderboard) - Team rankings
- [/points](#points) - Personal statistics
- [/progress](#progress) - Repository statistics
- [/challenge](#challenge) - Random contribution task
- [/scan](#scan) - Force repository scan
- [/link](#link) - Link GitHub account

---

## 🏆 /leaderboard

**Description:** Display the team contribution leaderboard with rankings.

**Usage:**
```
/leaderboard
```

**Output:**
- Top 10 contributors ranked by points
- Shows username, total points, commits, and files added
- Medal emojis for top 3 contributors

**Example:**
```
🏆 Team Leaderboard

🥇 Naveen — 85 pts (15 commits, 8 files)
🥈 Rahul — 60 pts (12 commits, 5 files)
🥉 Karthik — 45 pts (9 commits, 3 files)
4. Sarah — 30 pts (6 commits, 2 files)
5. Mike — 25 pts (5 commits, 1 files)
```

**Notes:**
- Updates in real-time after scans
- Shows GitHub username if linked, otherwise Discord username
- Empty if no contributions recorded yet

---

## 💎 /points

**Description:** View contribution statistics for yourself or another user.

**Usage:**
```
/points
/points @username
/points user:@teammate
```

**Parameters:**
- `user` (optional) - User to check stats for

**Output:**
- Total points earned
- Number of commits
- Files added
- Last activity timestamp

**Example:**
```
📊 Stats for Naveen

💎 Points: 85
📝 Commits: 15
📁 Files Added: 8
🕐 Last Activity: 2024-03-10 14:30:00
```

**Notes:**
- Defaults to your own stats if no user specified
- Requires `/link` to be used first to connect GitHub
- Shows 0 stats if user hasn't contributed yet

---

## 📈 /progress

**Description:** Show overall repository progress and statistics.

**Usage:**
```
/progress
```

**Output:**
- Total commits in repository
- Total files tracked
- Number of unique contributors
- Top contributors by commit count
- Total points awarded across team

**Example:**
```
📈 Repository Progress

📝 Total Commits: 142
📁 Total Files: 87
👥 Contributors: 5

Top Contributors:
  • Naveen: 45 commits
  • Rahul: 35 commits
  • Karthik: 28 commits
  • Sarah: 22 commits
  • Mike: 12 commits

💎 Total Points Awarded: 245
```

**Notes:**
- Reflects current state of GitHub repository
- Updated after each scan
- Requires successful repository connection

---

## 🎯 /challenge

**Description:** Get a random contribution challenge for inspiration.

**Usage:**
```
/challenge
```

**Output:**
Random task suggestion from categories:
- Security features
- Bug fixes
- Documentation
- Testing
- Code optimization
- UI improvements

**Example:**
```
🎯 Contribution Challenge

🔐 Add a security feature to the project

Complete this challenge to earn extra points!
```

**Notes:**
- Purely for gamification and inspiration
- Generates a new random challenge each time
- No point tracking for completing challenges

---

## 🔍 /scan

**Description:** Manually trigger a repository scan to update contribution points.

**Usage:**
```
/scan
```

**Process:**
1. Clones or updates repository
2. Analyzes all new commits since last scan
3. Awards points to contributors
4. Updates database
5. Shows scan results

**Output:**
- Number of commits processed
- Total points awarded
- Breakdown by contributor

**Example:**
```
✅ Scan Complete!

📝 Processed 8 commit(s)
💎 Awarded 47 total points

Points Breakdown:
• Naveen: +25 pts
• Rahul: +15 pts
• Karthik: +7 pts
```

**Notes:**
- Can take 10-30 seconds for large repositories
- Only processes commits since last scan
- Requires GITHUB_REPO to be configured
- Shows "No new commits" if everything is up to date

---

## 🔗 /link

**Description:** Link your Discord account to your GitHub username.

**Usage:**
```
/link github_username
/link naveen
```

**Parameters:**
- `github_username` (required) - Your exact GitHub username

**Output:**
Confirmation that accounts are linked

**Example:**
```
🔗 GitHub Account Linked

Successfully linked your Discord account to GitHub username: naveen

Next Steps:
Your contributions will now be tracked automatically! 
Use /scan to update your points.
```

**Notes:**
- **CRITICAL:** Must match your exact GitHub username (case-sensitive)
- Username is used to match Git commit authors
- Can be updated by running the command again
- Must be done before points can be tracked

**Troubleshooting:**
- If points aren't updating, verify the username matches your Git commits
- Check your Git configuration: `git config user.name`
- GitHub username is NOT the same as Git author name

---

## 🎮 Usage Tips

### First Time Setup

1. Link your GitHub account:
   ```
   /link your_github_username
   ```

2. Run initial scan:
   ```
   /scan
   ```

3. Check your points:
   ```
   /points
   ```

### Regular Usage

- Use `/scan` after pushing new commits
- Check `/leaderboard` to see rankings
- Use `/challenge` when looking for ideas
- Check `/progress` to monitor project growth

### Best Practices

- Link GitHub username as soon as you join
- Run `/scan` periodically to update points
- Verify your GitHub username matches Git commits
- Use `/progress` to track team milestones

---

## 🤖 Automatic Features

The bot also performs these actions automatically:

### Auto-Scan
- Scans repository every 12 hours
- Awards points automatically
- Posts updates to configured channel

### Notifications
When new commits are detected:
```
📊 New Contribution Detected

Author: Naveen
Message: Added entropy detection module
Points Awarded: +12 💎
New Files: 1 📁
Security Files: 1 🔐

Commit: abc1234
```

### Weekly Leaderboard
Automatic weekly leaderboard updates:
```
📅 Weekly Leaderboard Update

🥇 Naveen — 185 pts (35 commits, 18 files)
🥈 Rahul — 150 pts (30 commits, 12 files)
🥉 Karthik — 120 pts (25 commits, 10 files)

🎯 Keep up the great work, team!
```

---

## 🔧 Admin Commands

Currently, all commands are available to all users. Future versions may include:

- `/config` - Configure bot settings
- `/reset` - Reset points (admin only)
- `/import` - Import historical contributions
- `/export` - Export statistics to CSV

---

## ❓ FAQ

**Q: My points aren't updating. What's wrong?**  
A: Ensure you've run `/link` with your correct GitHub username. It must match your Git commit author name.

**Q: Can I see someone else's points?**  
A: Yes! Use `/points @username` to see any user's stats.

**Q: How often does the bot scan automatically?**  
A: Every 12 hours. You can also trigger manual scans with `/scan`.

**Q: What if I use multiple GitHub accounts?**  
A: Link the account you use for this project. Contact an admin if you need to change it.

**Q: Do I get points for old commits?**  
A: Yes! The first `/scan` will process all commits in the repository.

---

## 🆘 Command Errors

### "Link your GitHub username first"
- Run `/link your_github_username`
- Verify username is correct

### "Failed to update repository"
- Check GITHUB_REPO in configuration
- Verify repository is accessible
- Contact admin if it's a private repository

### "No stats available"
- Ensure you've linked your GitHub account
- Run `/scan` to process commits
- Verify you have commits in the repository

---

**For more help, see [SETUP_GUIDE.md](SETUP_GUIDE.md) or contact your team admin.**
