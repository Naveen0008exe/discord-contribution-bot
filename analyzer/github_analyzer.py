import os
import shutil
from git import Repo, GitCommandError
from typing import List, Dict, Optional
from datetime import datetime
import re

class GitHubAnalyzer:
    def __init__(self, repo_url: str, local_path: str = "./repo_clone", github_token: Optional[str] = None):
        """Initialize GitHub analyzer with repository URL."""
        self.repo_url = repo_url
        self.local_path = local_path
        self.github_token = github_token
        self.repo = None
        
        # Security-related keywords
        self.security_keywords = [
            'security', 'auth', 'authentication', 'authorization',
            'encryption', 'secret', 'scanner', 'vulnerability',
            'exploit', 'cve', 'crypto', 'secure', 'firewall',
            'intrusion', 'detection', 'malware', 'forensic'
        ]
    
    def clone_or_update_repo(self) -> bool:
        """Clone the repository if it doesn't exist, or pull latest changes."""
        try:
            if os.path.exists(self.local_path):
                print(f"📂 Repository already exists at {self.local_path}")
                self.repo = Repo(self.local_path)
                
                # Pull latest changes
                print("🔄 Pulling latest changes...")
                origin = self.repo.remotes.origin
                origin.pull()
                print("✅ Repository updated successfully")
            else:
                print(f"📥 Cloning repository from {self.repo_url}...")
                
                # Add token to URL if provided (for private repos)
                clone_url = self.repo_url
                if self.github_token and 'github.com' in self.repo_url:
                    clone_url = self.repo_url.replace('https://', f'https://{self.github_token}@')
                
                self.repo = Repo.clone_from(clone_url, self.local_path)
                print("✅ Repository cloned successfully")
            
            return True
        except GitCommandError as e:
            print(f"❌ Git error: {e}")
            return False
        except Exception as e:
            print(f"❌ Error cloning/updating repository: {e}")
            return False
    
    def get_recent_commits(self, since_commit: Optional[str] = None, max_count: int = 100) -> List[Dict]:
        """Get recent commits from the repository."""
        if not self.repo:
            print("❌ Repository not initialized")
            return []
        
        commits = []
        try:
            commit_iter = self.repo.iter_commits('HEAD', max_count=max_count)
            
            for commit in commit_iter:
                # Stop if we've reached the 'since_commit'
                if since_commit and commit.hexsha == since_commit:
                    break
                
                commit_data = {
                    'hash': commit.hexsha,
                    'short_hash': commit.hexsha[:7],
                    'author': commit.author.name,
                    'email': commit.author.email,
                    'message': commit.message.strip(),
                    'date': datetime.fromtimestamp(commit.committed_date),
                    'files_changed': self.get_files_changed(commit)
                }
                commits.append(commit_data)
            
            return commits
        except Exception as e:
            print(f"❌ Error getting commits: {e}")
            return []
    
    def get_files_changed(self, commit) -> List[str]:
        """Get list of files changed in a commit."""
        try:
            if not commit.parents:
                # First commit - get all files
                return [item.path for item in commit.tree.traverse() if item.type == 'blob']
            
            # Get diff from parent
            parent = commit.parents[0]
            diffs = parent.diff(commit)
            
            files = []
            for diff in diffs:
                if diff.a_path:
                    files.append(diff.a_path)
                if diff.b_path and diff.b_path != diff.a_path:
                    files.append(diff.b_path)
            
            return files
        except Exception as e:
            print(f"⚠️ Error getting files changed: {e}")
            return []
    
    def calculate_commit_points(self, commit_data: Dict) -> int:
        """Calculate points for a commit based on content and type."""
        points = 5  # Base points for any commit
        
        message = commit_data['message'].lower()
        files = commit_data.get('files_changed', [])
        
        # Bug fix bonus
        if any(keyword in message for keyword in ['fix', 'bug', 'patch', 'resolve']):
            points += 1
        
        # Documentation bonus
        if any(keyword in message for keyword in ['doc', 'readme', 'comment']):
            points -= 2  # Documentation gets fewer points
        
        # New files bonus
        new_files = sum(1 for f in files if self.is_new_file(commit_data['hash'], f))
        points += new_files * 10
        
        # Security-related files bonus
        security_files = sum(1 for f in files if self.is_security_related(f))
        if security_files > 0:
            points += security_files * 7
        
        return max(points, 1)  # Minimum 1 point
    
    def is_new_file(self, commit_hash: str, file_path: str) -> bool:
        """Check if a file is new in this commit."""
        try:
            commit = self.repo.commit(commit_hash)
            if not commit.parents:
                return True
            
            parent = commit.parents[0]
            diffs = parent.diff(commit)
            
            for diff in diffs:
                if diff.b_path == file_path and diff.new_file:
                    return True
            
            return False
        except:
            return False
    
    def is_security_related(self, file_path: str) -> bool:
        """Check if a file is security-related based on path and name."""
        file_lower = file_path.lower()
        
        # Check if any security keyword is in the file path
        return any(keyword in file_lower for keyword in self.security_keywords)
    
    def get_repository_stats(self) -> Dict:
        """Get overall repository statistics."""
        if not self.repo:
            return {}
        
        try:
            commits = list(self.repo.iter_commits('HEAD'))
            
            # Count files in the repository
            total_files = sum(1 for _ in self.repo.tree().traverse() if _.type == 'blob')
            
            # Get contributors
            contributors = {}
            for commit in commits:
                author = commit.author.name
                contributors[author] = contributors.get(author, 0) + 1
            
            stats = {
                'total_commits': len(commits),
                'total_files': total_files,
                'contributors': len(contributors),
                'top_contributors': sorted(contributors.items(), key=lambda x: x[1], reverse=True)[:5]
            }
            
            return stats
        except Exception as e:
            print(f"❌ Error getting repository stats: {e}")
            return {}
    
    def analyze_commit(self, commit_data: Dict) -> Dict:
        """Analyze a single commit and return contribution details."""
        points = self.calculate_commit_points(commit_data)
        
        files_changed = commit_data.get('files_changed', [])
        new_files = sum(1 for f in files_changed if self.is_new_file(commit_data['hash'], f))
        security_files = sum(1 for f in files_changed if self.is_security_related(f))
        
        analysis = {
            'author': commit_data['author'],
            'points': points,
            'commit_hash': commit_data['hash'],
            'short_hash': commit_data['short_hash'],
            'message': commit_data['message'],
            'files_changed': len(files_changed),
            'new_files': new_files,
            'security_files': security_files,
            'date': commit_data['date']
        }
        
        return analysis
    
    def get_commit_by_hash(self, commit_hash: str) -> Optional[Dict]:
        """Get a specific commit by its hash."""
        if not self.repo:
            return None
        
        try:
            commit = self.repo.commit(commit_hash)
            commit_data = {
                'hash': commit.hexsha,
                'short_hash': commit.hexsha[:7],
                'author': commit.author.name,
                'email': commit.author.email,
                'message': commit.message.strip(),
                'date': datetime.fromtimestamp(commit.committed_date),
                'files_changed': self.get_files_changed(commit)
            }
            return commit_data
        except Exception as e:
            print(f"❌ Error getting commit {commit_hash}: {e}")
            return None
    
    def cleanup(self):
        """Remove the cloned repository."""
        if os.path.exists(self.local_path):
            try:
                shutil.rmtree(self.local_path)
                print(f"🗑️ Cleaned up repository at {self.local_path}")
            except Exception as e:
                print(f"⚠️ Error cleaning up: {e}")
