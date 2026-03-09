import discord
from discord import app_commands
import os
import asyncio
from dotenv import load_dotenv

from database.db import Database
from analyzer.github_analyzer import GitHubAnalyzer
from scheduler.auto_scan import AutoScanner

# Import commands
from commands import leaderboard, progress, points, challenge, scan, link

# Load environment variables
load_dotenv()

# Configuration
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
GITHUB_REPO = os.getenv('GITHUB_REPO')
DISCORD_CHANNEL_ID = os.getenv('DISCORD_CHANNEL_ID')
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')  # Optional for private repos

class ContributionBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        
        super().__init__(intents=intents)
        
        self.tree = app_commands.CommandTree(self)
        self.database = Database()
        self.analyzer = None
        self.auto_scanner = None
        self.channel_id = int(DISCORD_CHANNEL_ID) if DISCORD_CHANNEL_ID else None
    
    async def setup_hook(self):
        """Setup hook called when the bot is ready."""
        print("🔧 Setting up bot...")
        
        # Initialize GitHub analyzer
        if GITHUB_REPO:
            self.analyzer = GitHubAnalyzer(GITHUB_REPO, github_token=GITHUB_TOKEN)
            print(f"📦 GitHub repository configured: {GITHUB_REPO}")
        else:
            print("⚠️ No GitHub repository configured. Set GITHUB_REPO in .env")
        
        # Setup commands
        self.setup_commands()
        
        # Sync commands
        await self.tree.sync()
        print("✅ Commands synced")
    
    def setup_commands(self):
        """Setup all slash commands."""
        leaderboard.setup_command(self.tree, self.database)
        challenge.setup_command(self.tree)
        link.setup_command(self.tree, self.database)
        
        if self.analyzer:
            progress.setup_command(self.tree, self.database, self.analyzer)
            scan.setup_command(self.tree, self.database, self.analyzer, self.channel_id)
        
        points.setup_command(self.tree, self.database)
    
    async def on_ready(self):
        """Called when the bot is ready."""
        print(f"\n{'=' * 50}")
        print(f"✅ Bot is ready!")
        print(f"👤 Logged in as: {self.user.name} (ID: {self.user.id})")
        print(f"🌐 Connected to {len(self.guilds)} server(s)")
        print(f"{'=' * 50}\n")
        
        # Start auto-scanner if repository is configured
        if self.analyzer and self.channel_id:
            self.auto_scanner = AutoScanner(self, self.analyzer, self.database, self.channel_id)
            asyncio.create_task(self.auto_scanner.start())
            print("🤖 Auto-scanner initialized")
        
        # Set bot status
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="contributions | /help"
            )
        )
    
    async def on_guild_join(self, guild):
        """Called when the bot joins a new server."""
        print(f"✅ Joined new server: {guild.name} (ID: {guild.id})")
        
        # Send welcome message to the first available text channel
        for channel in guild.text_channels:
            if channel.permissions_for(guild.me).send_messages:
                embed = discord.Embed(
                    title="👋 Thanks for adding me!",
                    description=(
                        "I'm a contribution tracking bot for your cybersecurity project.\n\n"
                        "**Quick Start:**\n"
                        "1. Link your GitHub: `/link <username>`\n"
                        "2. Scan repository: `/scan`\n"
                        "3. View leaderboard: `/leaderboard`\n\n"
                        "**All Commands:**\n"
                        "`/leaderboard` - Team rankings\n"
                        "`/points` - Your stats\n"
                        "`/progress` - Repo stats\n"
                        "`/challenge` - Random task\n"
                        "`/scan` - Update points\n"
                        "`/link` - Connect GitHub\n"
                    ),
                    color=discord.Color.blue()
                )
                await channel.send(embed=embed)
                break

def main():
    """Main entry point."""
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║       Discord Contribution Tracker Bot               ║
    ║       For Cybersecurity Projects                     ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    # Validate configuration
    if not DISCORD_TOKEN:
        print("❌ ERROR: DISCORD_TOKEN not found in .env file")
        print("Please create a .env file with your Discord bot token")
        return
    
    if not GITHUB_REPO:
        print("⚠️ WARNING: GITHUB_REPO not configured")
        print("Repository scanning will be disabled until you set GITHUB_REPO in .env")
    
    if not DISCORD_CHANNEL_ID:
        print("⚠️ WARNING: DISCORD_CHANNEL_ID not configured")
        print("Automatic notifications will be disabled")
    
    # Create and run bot
    bot = ContributionBot()
    
    try:
        print("\n🚀 Starting bot...\n")
        bot.run(DISCORD_TOKEN)
    except discord.LoginFailure:
        print("\n❌ ERROR: Invalid Discord token")
        print("Please check your DISCORD_TOKEN in the .env file")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

if __name__ == "__main__":
    main()
