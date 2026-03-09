import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Tuple

class Database:
    def __init__(self, db_path: str = "contributions.db"):
        """Initialize database connection and create tables if they don't exist."""
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get a database connection."""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Create the database tables if they don't exist."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discord_user_id TEXT UNIQUE NOT NULL,
                discord_username TEXT NOT NULL,
                github_username TEXT,
                points INTEGER DEFAULT 0,
                commit_count INTEGER DEFAULT 0,
                files_added INTEGER DEFAULT 0,
                last_activity TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contributions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                contribution_type TEXT NOT NULL,
                points INTEGER NOT NULL,
                description TEXT,
                commit_hash TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS repository_state (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_commit_hash TEXT,
                last_scan_time TEXT,
                total_commits INTEGER DEFAULT 0,
                total_files INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✅ Database initialized successfully")
    
    def add_user(self, discord_user_id: str, discord_username: str, github_username: Optional[str] = None):
        """Add a new user or update existing user."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (discord_user_id, discord_username, github_username)
                VALUES (?, ?, ?)
                ON CONFLICT(discord_user_id) DO UPDATE SET
                    discord_username = excluded.discord_username,
                    github_username = COALESCE(excluded.github_username, github_username)
            ''', (discord_user_id, discord_username, github_username))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding user: {e}")
            return False
        finally:
            conn.close()
    
    def get_user_by_discord_id(self, discord_user_id: str):
        """Get user by Discord ID."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE discord_user_id = ?', (discord_user_id,))
        user = cursor.fetchone()
        conn.close()
        
        return user
    
    def get_user_by_github_username(self, github_username: str):
        """Get user by GitHub username."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE github_username = ?', (github_username,))
        user = cursor.fetchone()
        conn.close()
        
        return user
    
    def add_points(self, github_username: str, points: int, contribution_type: str, 
                   description: str = "", commit_hash: str = ""):
        """Add points to a user based on their GitHub username."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Get user by GitHub username
            cursor.execute('SELECT id FROM users WHERE github_username = ?', (github_username,))
            user = cursor.fetchone()
            
            if not user:
                # Create a placeholder user if they don't exist
                cursor.execute('''
                    INSERT INTO users (discord_user_id, discord_username, github_username)
                    VALUES (?, ?, ?)
                ''', (f"github_{github_username}", github_username, github_username))
                user_id = cursor.lastrowid
            else:
                user_id = user[0]
            
            # Update user points and stats
            cursor.execute('''
                UPDATE users 
                SET points = points + ?,
                    commit_count = commit_count + 1,
                    last_activity = ?
                WHERE id = ?
            ''', (points, datetime.now().isoformat(), user_id))
            
            # Record the contribution
            cursor.execute('''
                INSERT INTO contributions (user_id, contribution_type, points, description, commit_hash)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, contribution_type, points, description, commit_hash))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding points: {e}")
            return False
        finally:
            conn.close()
    
    def increment_files_added(self, github_username: str, count: int = 1):
        """Increment the files_added counter for a user."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE users 
                SET files_added = files_added + ?
                WHERE github_username = ?
            ''', (count, github_username))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error incrementing files: {e}")
            return False
        finally:
            conn.close()
    
    def get_leaderboard(self, limit: int = 10) -> List[Tuple]:
        """Get top users by points."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT discord_username, github_username, points, commit_count, files_added
            FROM users
            ORDER BY points DESC
            LIMIT ?
        ''', (limit,))
        
        leaderboard = cursor.fetchall()
        conn.close()
        
        return leaderboard
    
    def get_user_stats(self, discord_user_id: str):
        """Get detailed stats for a specific user."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT discord_username, github_username, points, commit_count, 
                   files_added, last_activity
            FROM users
            WHERE discord_user_id = ?
        ''', (discord_user_id,))
        
        stats = cursor.fetchone()
        conn.close()
        
        return stats
    
    def update_repository_state(self, last_commit_hash: str, total_commits: int, total_files: int):
        """Update the repository scan state."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO repository_state (last_commit_hash, last_scan_time, total_commits, total_files)
                VALUES (?, ?, ?, ?)
            ''', (last_commit_hash, datetime.now().isoformat(), total_commits, total_files))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating repository state: {e}")
            return False
        finally:
            conn.close()
    
    def get_repository_state(self):
        """Get the latest repository state."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT last_commit_hash, last_scan_time, total_commits, total_files
            FROM repository_state
            ORDER BY id DESC
            LIMIT 1
        ''')
        
        state = cursor.fetchone()
        conn.close()
        
        return state
    
    def get_total_points(self) -> int:
        """Get total points across all users."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT SUM(points) FROM users')
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result[0] else 0
