import discord
from discord import app_commands
from utils.helpers import get_random_challenge

class ChallengeCommand:
    def __init__(self):
        pass
    
    async def execute(self, interaction: discord.Interaction):
        """Execute the challenge command."""
        try:
            # Get random challenge
            challenge = get_random_challenge()
            
            # Create embed
            embed = discord.Embed(
                title="🎯 Contribution Challenge",
                description=challenge,
                color=discord.Color.purple()
            )
            
            embed.set_footer(text="Complete this challenge to earn extra points!")
            
            await interaction.response.send_message(embed=embed)
        
        except Exception as e:
            await interaction.response.send_message(f"❌ Error generating challenge: {str(e)}")

def setup_command(tree: app_commands.CommandTree):
    """Setup the challenge command."""
    cmd = ChallengeCommand()
    
    @tree.command(name="challenge", description="Get a random contribution challenge")
    async def challenge(interaction: discord.Interaction):
        await cmd.execute(interaction)
    
    return challenge
