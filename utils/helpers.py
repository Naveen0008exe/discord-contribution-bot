import random
from typing import List

# Random contribution challenges for gamification
CHALLENGES = [
    "🔐 Add a security feature to the project",
    "🐛 Fix a bug in the codebase",
    "📝 Write documentation for a module",
    "🧪 Add unit tests for a feature",
    "🔍 Implement a vulnerability scanner",
    "🛡️ Add input validation to a function",
    "📊 Create a data visualization feature",
    "🔑 Implement authentication mechanism",
    "🚀 Optimize code performance",
    "🎨 Improve UI/UX design",
    "🔒 Add encryption to sensitive data",
    "📈 Add logging and monitoring",
    "🌐 Add API endpoint documentation",
    "🧹 Refactor legacy code",
    "⚡ Implement caching mechanism",
    "🔔 Add notification system",
    "📦 Create a reusable module",
    "🎯 Implement rate limiting",
    "🔧 Add configuration management",
    "📱 Make the project mobile-friendly"
]

def get_random_challenge() -> str:
    """Get a random contribution challenge."""
    return random.choice(CHALLENGES)

def format_leaderboard(leaderboard_data: List[tuple], show_header: bool = True) -> str:
    """Format leaderboard data into a readable string."""
    if not leaderboard_data:
        return "No contributors yet! Start contributing to appear on the leaderboard."
    
    output = []
    
    if show_header:
        output.append("🏆 **Team Leaderboard**\n")
    
    medals = ["🥇", "🥈", "🥉"]
    
    for idx, user_data in enumerate(leaderboard_data, 1):
        discord_name, github_name, points, commits, files = user_data
        
        # Use medal for top 3, otherwise number
        rank_symbol = medals[idx - 1] if idx <= 3 else f"{idx}."
        
        # Use GitHub name if available, otherwise Discord name
        display_name = github_name if github_name else discord_name
        
        output.append(f"{rank_symbol} **{display_name}** — {points} pts ({commits} commits, {files} files)")
    
    return "\n".join(output)

def format_user_stats(stats: tuple) -> str:
    """Format user statistics into a readable string."""
    if not stats:
        return "No stats available. Link your GitHub username first!"
    
    discord_name, github_name, points, commits, files, last_activity = stats
    
    display_name = github_name if github_name else discord_name
    
    output = [
        f"📊 **Stats for {display_name}**\n",
        f"💎 Points: **{points}**",
        f"📝 Commits: **{commits}**",
        f"📁 Files Added: **{files}**",
        f"🕐 Last Activity: {last_activity if last_activity else 'Never'}"
    ]
    
    return "\n".join(output)

def format_progress(repo_stats: dict, db_stats: dict = None) -> str:
    """Format repository progress into a readable string."""
    output = ["📈 **Repository Progress**\n"]
    
    if repo_stats:
        output.append(f"📝 Total Commits: **{repo_stats.get('total_commits', 0)}**")
        output.append(f"📁 Total Files: **{repo_stats.get('total_files', 0)}**")
        output.append(f"👥 Contributors: **{repo_stats.get('contributors', 0)}**")
        
        if repo_stats.get('top_contributors'):
            output.append("\n**Top Contributors:**")
            for name, count in repo_stats['top_contributors']:
                output.append(f"  • {name}: {count} commits")
    
    if db_stats:
        output.append(f"\n💎 Total Points Awarded: **{db_stats.get('total_points', 0)}**")
    
    return "\n".join(output)

def create_contribution_embed_data(analysis: dict) -> dict:
    """Create embed data for a contribution notification."""
    description_parts = [
        f"**Author:** {analysis['author']}",
        f"**Message:** {analysis['message'][:100]}{'...' if len(analysis['message']) > 100 else ''}",
        f"**Points Awarded:** +{analysis['points']} 💎"
    ]
    
    if analysis['new_files'] > 0:
        description_parts.append(f"**New Files:** {analysis['new_files']} 📁")
    
    if analysis['security_files'] > 0:
        description_parts.append(f"**Security Files:** {analysis['security_files']} 🔐")
    
    return {
        'title': f"📊 New Contribution Detected",
        'description': "\n".join(description_parts),
        'color': 0x00FF00,  # Green
        'footer': f"Commit: {analysis['short_hash']}"
    }

def truncate_message(message: str, max_length: int = 100) -> str:
    """Truncate a message to a maximum length."""
    if len(message) <= max_length:
        return message
    return message[:max_length - 3] + "..."

def extract_github_username_from_email(email: str) -> str:
    """Extract potential GitHub username from email."""
    # Simple heuristic: take the part before @
    if '@' in email:
        return email.split('@')[0]
    return email
