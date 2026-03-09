# Deployment Guide

This guide covers deploying your Discord Contribution Bot to various platforms for 24/7 operation.

---

## 📋 Table of Contents

1. [Local Development](#local-development)
2. [Linux Server (Systemd)](#linux-server-systemd)
3. [Raspberry Pi](#raspberry-pi)
4. [Heroku](#heroku)
5. [Railway](#railway)
6. [DigitalOcean](#digitalocean)
7. [AWS EC2](#aws-ec2)
8. [Docker](#docker)

---

## 💻 Local Development

**Best for:** Testing and development

### Setup

```bash
# Clone repository
cd discord-contribution-bot

# Install dependencies
pip install -r requirements.txt

# Configure .env
cp .env.example .env
nano .env

# Run bot
python main.py
```

### Keep Running

**Option 1: Terminal (simple)**
```bash
python main.py
# Keep terminal open
```

**Option 2: Screen (Linux/macOS)**
```bash
screen -S discordbot
python main.py
# Detach: Ctrl+A, then D
# Reattach: screen -r discordbot
```

**Option 3: tmux (Linux/macOS)**
```bash
tmux new -s discordbot
python main.py
# Detach: Ctrl+B, then D
# Reattach: tmux attach -t discordbot
```

---

## 🐧 Linux Server (Systemd)

**Best for:** Production deployment on Linux servers

### Step 1: Prepare Files

```bash
# Clone to permanent location
cd /opt
sudo git clone <your-repo> discord-bot
cd discord-bot

# Install dependencies
sudo pip3 install -r requirements.txt

# Configure
sudo cp .env.example .env
sudo nano .env
```

### Step 2: Create Service File

Create `/etc/systemd/system/discord-bot.service`:

```ini
[Unit]
Description=Discord Contribution Tracker Bot
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/discord-bot
ExecStart=/usr/bin/python3 /opt/discord-bot/main.py
Restart=always
RestartSec=10

# Security
NoNewPrivileges=true
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

### Step 3: Enable and Start

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service (start on boot)
sudo systemctl enable discord-bot

# Start service
sudo systemctl start discord-bot

# Check status
sudo systemctl status discord-bot

# View logs
sudo journalctl -u discord-bot -f
```

### Management Commands

```bash
# Start
sudo systemctl start discord-bot

# Stop
sudo systemctl stop discord-bot

# Restart
sudo systemctl restart discord-bot

# Status
sudo systemctl status discord-bot

# Logs
sudo journalctl -u discord-bot -n 50
```

---

## 🥧 Raspberry Pi

**Best for:** Low-cost 24/7 hosting at home

### Step 1: Setup Raspberry Pi

```bash
# Update system
sudo apt update
sudo apt upgrade -y

# Install Python and Git
sudo apt install python3 python3-pip git -y

# Install dependencies
sudo apt install python3-venv -y
```

### Step 2: Install Bot

```bash
# Clone repository
cd /home/pi
git clone <your-repo> discord-bot
cd discord-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
nano .env
```

### Step 3: Auto-Start on Boot

Create `/etc/systemd/system/discord-bot.service`:

```ini
[Unit]
Description=Discord Contribution Bot
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/discord-bot
ExecStart=/home/pi/discord-bot/venv/bin/python /home/pi/discord-bot/main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable discord-bot
sudo systemctl start discord-bot
```

---

## ☁️ Heroku

**Best for:** Free cloud hosting (with limitations)

### Step 1: Prepare Files

Create `Procfile`:

```
worker: python main.py
```

Create `runtime.txt`:

```
python-3.11.7
```

### Step 2: Deploy

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-bot-name

# Set environment variables
heroku config:set DISCORD_TOKEN=your_token
heroku config:set GITHUB_REPO=your_repo_url
heroku config:set DISCORD_CHANNEL_ID=your_channel_id

# Deploy
git push heroku main

# Scale worker
heroku ps:scale worker=1

# View logs
heroku logs --tail
```

### Management

```bash
# Restart
heroku restart

# Stop
heroku ps:scale worker=0

# Start
heroku ps:scale worker=1

# Logs
heroku logs --tail
```

**Note:** Heroku free tier has limited hours. Consider upgrading for 24/7 operation.

---

## 🚂 Railway

**Best for:** Modern cloud hosting with free tier

### Step 1: Setup

1. Go to [railway.app](https://railway.app)
2. Sign in with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your repository

### Step 2: Configure

1. In Railway dashboard, click "Variables"
2. Add:
   - `DISCORD_TOKEN`
   - `GITHUB_REPO`
   - `DISCORD_CHANNEL_ID`

### Step 3: Deploy

Railway automatically deploys on git push.

```bash
git push origin main
# Railway auto-deploys
```

### Management

- View logs in Railway dashboard
- Restart from dashboard
- Monitor usage and costs

---

## 🌊 DigitalOcean

**Best for:** Reliable cloud VPS hosting

### Step 1: Create Droplet

1. Create Ubuntu 22.04 droplet ($6/month)
2. SSH into droplet
3. Update system:

```bash
apt update && apt upgrade -y
apt install python3 python3-pip git -y
```

### Step 2: Install Bot

```bash
cd /opt
git clone <your-repo> discord-bot
cd discord-bot
pip3 install -r requirements.txt
cp .env.example .env
nano .env
```

### Step 3: Setup Service

Follow [Linux Server (Systemd)](#linux-server-systemd) instructions above.

### Optional: Setup Firewall

```bash
ufw allow ssh
ufw allow 8080/tcp  # If using webhooks
ufw enable
```

---

## ☁️ AWS EC2

**Best for:** Enterprise-grade hosting

### Step 1: Launch Instance

1. Launch Ubuntu 22.04 t2.micro (free tier)
2. Configure security group:
   - Allow SSH (port 22)
   - Allow HTTP (port 8080) if using webhooks
3. Download key pair

### Step 2: Connect and Install

```bash
# Connect
ssh -i your-key.pem ubuntu@your-instance-ip

# Update system
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip git -y

# Install bot
cd /home/ubuntu
git clone <your-repo> discord-bot
cd discord-bot
pip3 install -r requirements.txt

# Configure
cp .env.example .env
nano .env
```

### Step 3: Setup Service

Create systemd service (see Linux Server section above).

---

## 🐳 Docker

**Best for:** Containerized deployment

### Step 1: Create Dockerfile

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run bot
CMD ["python", "main.py"]
```

### Step 2: Create docker-compose.yml

```yaml
version: '3.8'

services:
  discord-bot:
    build: .
    environment:
      - DISCORD_TOKEN=${DISCORD_TOKEN}
      - GITHUB_REPO=${GITHUB_REPO}
      - DISCORD_CHANNEL_ID=${DISCORD_CHANNEL_ID}
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

### Step 3: Deploy

```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Restart
docker-compose restart
```

---

## 🔧 General Best Practices

### Environment Variables

Never commit `.env` to version control:

```bash
# Add to .gitignore
echo ".env" >> .gitignore
```

### Monitoring

Setup monitoring for:
- Bot uptime
- Error logs
- Database size
- Memory usage

### Backups

Backup your database regularly:

```bash
# Backup
cp contributions.db contributions.db.backup

# Scheduled backup (cron)
0 0 * * * cp /path/to/contributions.db /path/to/backup/contributions-$(date +\%Y\%m\%d).db
```

### Updates

Keep bot updated:

```bash
# Pull latest code
git pull

# Update dependencies
pip install -r requirements.txt --upgrade

# Restart service
sudo systemctl restart discord-bot
```

### Security

- Use strong tokens
- Keep dependencies updated
- Limit file permissions
- Use firewalls
- Monitor logs

---

## 📊 Cost Comparison

| Platform | Cost | Best For |
|----------|------|----------|
| Local/Raspberry Pi | $0-50 | Development, learning |
| Heroku | $0-7/month | Small projects |
| Railway | $0-5/month | Modern stack |
| DigitalOcean | $6/month | Reliability |
| AWS EC2 | $0-10/month | Enterprise |

---

## 🆘 Troubleshooting

### Bot Crashes on Startup

```bash
# Check logs
sudo journalctl -u discord-bot -n 50

# Common issues:
# - Invalid token
# - Missing .env file
# - Permission errors
```

### High Memory Usage

```bash
# Monitor memory
free -h

# Restart bot
sudo systemctl restart discord-bot
```

### Database Locked

```bash
# Check if multiple instances running
ps aux | grep main.py

# Kill extra instances
sudo systemctl restart discord-bot
```

---

## 📝 Recommended Setup

For production use:

1. **Development:** Local machine
2. **Testing:** Raspberry Pi or Heroku
3. **Production:** DigitalOcean or AWS EC2
4. **Enterprise:** AWS with monitoring

---

**Choose the platform that best fits your needs and budget!**
