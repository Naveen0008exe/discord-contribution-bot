import discord
from discord import app_commands

class LinkCommand:
    def __init__(self, database):
        self.database = database
    
    async def execute(self, interaction: discord.Interaction, github_username: str):
        """Execute the link command to connect Discord user with GitHub username."""
        await interaction.response.defer()
        
        try:
            # Add or update user
            self.database.add_user(
                discord_user_id=str(interaction.user.id),
                discord_username=interaction.user.name,
                github_username=github_username
            )
            
            # Create success embed
            embed = discord.Embed(
                title="🔗 GitHub Account Linked",
                description=f"Successfully linked your Discord account to GitHub username: **{github_username}**",
                color=discord.Color.green()
            )
            
            embed.add_field(
                name="Next Steps",
                value="Your contributions will now be tracked automatically! Use `/scan` to update your points.",
                inline=False
            )
            
            await interaction.followup.send(embed=embed)
        
        except Exception as e:
            await interaction.followup.send(f"❌ Error linking account: {str(e)}")

def setup_command(tree: app_commands.CommandTree, database):
    """Setup the link command."""
    cmd = LinkCommand(database)
    
    @tree.command(name="link", description="Link your Discord account to your GitHub username")
    @app_commands.describe(github_username="Your GitHub username")
    async def link(interaction: discord.Interaction, github_username: str):
        await cmd.execute(interaction, github_username)
    
    return link
