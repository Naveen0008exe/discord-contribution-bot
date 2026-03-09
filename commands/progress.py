import discord
from discord import app_commands
from utils.helpers import format_progress

class ProgressCommand:
    def __init__(self, database, analyzer):
        self.database = database
        self.analyzer = analyzer
    
    async def execute(self, interaction: discord.Interaction):
        """Execute the progress command."""
        await interaction.response.defer()
        
        try:
            # Get repository stats
            repo_stats = self.analyzer.get_repository_stats()
            
            # Get database stats
            total_points = self.database.get_total_points()
            db_stats = {'total_points': total_points}
            
            # Format progress
            progress_text = format_progress(repo_stats, db_stats)
            
            # Create embed
            embed = discord.Embed(
                title="📈 Repository Progress",
                description=progress_text,
                color=discord.Color.blue()
            )
            
            # Get repository state
            repo_state = self.database.get_repository_state()
            if repo_state:
                last_scan = repo_state[1]
                embed.set_footer(text=f"Last scanned: {last_scan}")
            
            await interaction.followup.send(embed=embed)
        
        except Exception as e:
            await interaction.followup.send(f"❌ Error fetching progress: {str(e)}")

def setup_command(tree: app_commands.CommandTree, database, analyzer):
    """Setup the progress command."""
    cmd = ProgressCommand(database, analyzer)
    
    @tree.command(name="progress", description="Show repository progress and statistics")
    async def progress(interaction: discord.Interaction):
        await cmd.execute(interaction)
    
    return progress
