import discord
from discord import app_commands
from utils.helpers import format_user_stats

class PointsCommand:
    def __init__(self, database):
        self.database = database
    
    async def execute(self, interaction: discord.Interaction, user: discord.User = None):
        """Execute the points command."""
        await interaction.response.defer()
        
        try:
            # Determine which user to check
            target_user = user if user else interaction.user
            
            # Get user stats
            stats = self.database.get_user_stats(str(target_user.id))
            
            if not stats:
                # Create user if they don't exist
                self.database.add_user(str(target_user.id), target_user.name)
                stats = self.database.get_user_stats(str(target_user.id))
            
            # Format stats
            stats_text = format_user_stats(stats)
            
            # Create embed
            embed = discord.Embed(
                title=f"📊 Contribution Stats",
                description=stats_text,
                color=discord.Color.green()
            )
            
            # Set user avatar as thumbnail
            if target_user.avatar:
                embed.set_thumbnail(url=target_user.avatar.url)
            
            await interaction.followup.send(embed=embed)
        
        except Exception as e:
            await interaction.followup.send(f"❌ Error fetching stats: {str(e)}")

def setup_command(tree: app_commands.CommandTree, database):
    """Setup the points command."""
    cmd = PointsCommand(database)
    
    @tree.command(name="points", description="Show your contribution points and stats")
    @app_commands.describe(user="User to check stats for (optional)")
    async def points(interaction: discord.Interaction, user: discord.User = None):
        await cmd.execute(interaction, user)
    
    return points
