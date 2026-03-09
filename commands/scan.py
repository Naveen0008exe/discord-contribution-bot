import discord
from discord import app_commands

class ScanCommand:
    def __init__(self, database, analyzer, channel_id):
        self.database = database
        self.analyzer = analyzer
        self.channel_id = channel_id
    
    async def execute(self, interaction: discord.Interaction):
        """Execute the scan command."""
        await interaction.response.defer()
        
        try:
            await interaction.followup.send("🔍 Starting repository scan... This may take a moment.")
            
            # Update repository
            success = self.analyzer.clone_or_update_repo()
            if not success:
                await interaction.followup.send("❌ Failed to update repository. Check your configuration.")
                return
            
            # Get last scanned commit
            repo_state = self.database.get_repository_state()
            last_commit = repo_state[0] if repo_state else None
            
            # Get new commits
            commits = self.analyzer.get_recent_commits(since_commit=last_commit, max_count=100)
            
            if not commits:
                await interaction.followup.send("✅ No new commits found. Everything is up to date!")
                return
            
            # Process commits
            contributions = []
            for commit_data in reversed(commits):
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
            self.database.update_repository_state(
                last_commit_hash=commits[0]['hash'],
                total_commits=repo_stats.get('total_commits', 0),
                total_files=repo_stats.get('total_files', 0)
            )
            
            # Send results
            total_points = sum(c['points'] for c in contributions)
            
            result_msg = f"✅ **Scan Complete!**\n\n"
            result_msg += f"📝 Processed {len(contributions)} commit(s)\n"
            result_msg += f"💎 Awarded {total_points} total points\n\n"
            
            # Show top contributors from this scan
            contributor_points = {}
            for contrib in contributions:
                author = contrib['author']
                contributor_points[author] = contributor_points.get(author, 0) + contrib['points']
            
            if contributor_points:
                result_msg += "**Points Breakdown:**\n"
                for author, pts in sorted(contributor_points.items(), key=lambda x: x[1], reverse=True):
                    result_msg += f"• {author}: +{pts} pts\n"
            
            embed = discord.Embed(
                title="🔍 Repository Scan Results",
                description=result_msg,
                color=discord.Color.green()
            )
            
            await interaction.followup.send(embed=embed)
        
        except Exception as e:
            await interaction.followup.send(f"❌ Error during scan: {str(e)}")

def setup_command(tree: app_commands.CommandTree, database, analyzer, channel_id):
    """Setup the scan command."""
    cmd = ScanCommand(database, analyzer, channel_id)
    
    @tree.command(name="scan", description="Force a repository scan and update points")
    async def scan(interaction: discord.Interaction):
        await cmd.execute(interaction)
    
    return scan
