import asyncio
from datetime import datetime
from typing import Optional

class AutoScanner:
    def __init__(self, bot, analyzer, database, channel_id: Optional[int] = None):
        """Initialize the auto scanner."""
        self.bot = bot
        self.analyzer = analyzer
        self.database = database
        self.channel_id = channel_id
        self.is_running = False
        self.scan_interval = 12 * 60 * 60  # 12 hours in seconds
    
    async def start(self):
        """Start the automatic scanning loop."""
        self.is_running = True
        print("🤖 Auto-scanner started (scanning every 12 hours)")
        
        while self.is_running:
            try:
                await asyncio.sleep(self.scan_interval)
                await self.perform_scan()
            except Exception as e:
                print(f"❌ Error in auto-scanner: {e}")
                await asyncio.sleep(300)  # Wait 5 minutes before retrying
    
    async def perform_scan(self):
        """Perform a repository scan and update points."""
        print(f"\n🔍 Auto-scan started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        try:
            # Update repository
            success = self.analyzer.clone_or_update_repo()
            if not success:
                print("❌ Failed to update repository")
                return
            
            # Get last scanned commit
            repo_state = self.database.get_repository_state()
            last_commit = repo_state[0] if repo_state else None
            
            # Get new commits
            commits = self.analyzer.get_recent_commits(since_commit=last_commit, max_count=50)
            
            if not commits:
                print("✅ No new commits found")
                return
            
            print(f"📝 Found {len(commits)} new commit(s)")
            
            # Process each commit
            contributions = []
            for commit_data in reversed(commits):  # Process oldest first
                analysis = self.analyzer.analyze_commit(commit_data)
                
                # Add points to database
                self.database.add_points(
                    github_username=analysis['author'],
                    points=analysis['points'],
                    contribution_type='commit',
                    description=analysis['message'],
                    commit_hash=analysis['commit_hash']
                )
                
                # Update files count
                if analysis['new_files'] > 0:
                    self.database.increment_files_added(analysis['author'], analysis['new_files'])
                
                contributions.append(analysis)
            
            # Update repository state
            repo_stats = self.analyzer.get_repository_stats()
            if commits:
                self.database.update_repository_state(
                    last_commit_hash=commits[0]['hash'],
                    total_commits=repo_stats.get('total_commits', 0),
                    total_files=repo_stats.get('total_files', 0)
                )
            
            print(f"✅ Processed {len(contributions)} contribution(s)")
            
            # Send notification to Discord if channel is configured
            if self.channel_id and contributions:
                await self.send_scan_notification(contributions)
        
        except Exception as e:
            print(f"❌ Error during auto-scan: {e}")
    
    async def send_scan_notification(self, contributions: list):
        """Send notification about new contributions to Discord."""
        try:
            channel = self.bot.get_channel(self.channel_id)
            if not channel:
                print(f"⚠️ Could not find channel with ID {self.channel_id}")
                return
            
            # Create summary message
            total_points = sum(c['points'] for c in contributions)
            
            message = f"🔄 **Auto-Scan Complete**\n\n"
            message += f"📝 {len(contributions)} new commit(s) processed\n"
            message += f"💎 {total_points} total points awarded\n\n"
            
            # List contributions
            message += "**Recent Contributions:**\n"
            for contrib in contributions[:5]:  # Show up to 5
                message += f"• **{contrib['author']}** (+{contrib['points']} pts): {contrib['message'][:50]}...\n"
            
            if len(contributions) > 5:
                message += f"\n_...and {len(contributions) - 5} more_"
            
            await channel.send(message)
            print(f"✅ Scan notification sent to channel {self.channel_id}")
        
        except Exception as e:
            print(f"❌ Error sending scan notification: {e}")
    
    def stop(self):
        """Stop the automatic scanning loop."""
        self.is_running = False
        print("🛑 Auto-scanner stopped")
    
    async def send_weekly_leaderboard(self):
        """Send weekly leaderboard (can be called separately)."""
        try:
            if not self.channel_id:
                return
            
            channel = self.bot.get_channel(self.channel_id)
            if not channel:
                return
            
            leaderboard = self.database.get_leaderboard(limit=10)
            
            if not leaderboard:
                return
            
            from utils.helpers import format_leaderboard
            
            message = "📅 **Weekly Leaderboard Update**\n\n"
            message += format_leaderboard(leaderboard, show_header=False)
            message += "\n\n🎯 Keep up the great work, team!"
            
            await channel.send(message)
            print("✅ Weekly leaderboard sent")
        
        except Exception as e:
            print(f"❌ Error sending weekly leaderboard: {e}")
