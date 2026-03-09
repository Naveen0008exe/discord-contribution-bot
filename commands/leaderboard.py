import discord
from discord import app_commands
from utils.helpers import format_leaderboard

class LeaderboardCommand:
    def __init__(self, database):
        self.database = database
    
    async def execute(self, interaction: discord.Interaction):
        """Execute the leaderboard command."""
        await interaction.response.defer()
        
        try:
            # Get leaderboard data
            leaderboard = self.database.get_leaderboard(limit=10)
            
            # Format the leaderboard
            leaderboard_text = format_leaderboard(leaderboard, show_header=False)
            
            # Create embed
            embed = discord.Embed(
                title="🏆 Team Leaderboard",
                description=leaderboard_text,
                color=discord.Color.gold()
            )
            
            embed.set_footer(text="Keep contributing to climb the ranks!")
            
            await interaction.followup.send(embed=embed)
        
        except Exception as e:
            await interaction.followup.send(f"❌ Error fetching leaderboard: {str(e)}")

def setup_command(tree: app_commands.CommandTree, database):
    """Setup the leaderboard command."""
    cmd = LeaderboardCommand(database)
    
    @tree.command(name="leaderboard", description="Show the team contribution leaderboard")
    async def leaderboard(interaction: discord.Interaction):
        await cmd.execute(interaction)
    
    return leaderboard
