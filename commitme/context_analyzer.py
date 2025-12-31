"""Context-aware git history analysis for understanding WHY changes were made.

This is the KEY DIFFERENTIATOR - analyzing git history to understand
the reasoning behind changes, not just what changed.
"""

from typing import Dict, List, Optional
from git import Repo, Commit
from pathlib import Path
from commitme.git_analyzer import GitAnalyzer


class ContextAnalyzer:
    """Extracts context from git history to understand WHY changes were made."""
    
    def __init__(self, git_analyzer: GitAnalyzer):
        """Initialize context analyzer.
        
        Args:
            git_analyzer: GitAnalyzer instance
        """
        self.git_analyzer = git_analyzer
        self.repo = git_analyzer.repo
    
    def get_recent_commits(self, depth: int = 3) -> List[Dict]:
        """Get last N commits for context.
        
        Args:
            depth: Number of commits to retrieve
        
        Returns:
            List of commit dictionaries with message, hash, files, stats
        """
        commits = []
        for commit in self.repo.iter_commits(max_count=depth):
            commits.append({
                "hash": commit.hexsha[:8],
                "message": commit.message.strip(),
                "author": commit.author.name,
                "date": commit.committed_datetime.isoformat(),
                "files": list(commit.stats.files.keys()),
                "stats": commit.stats.total,
            })
        
        return commits
    
    def find_related_commits(self, changed_files: List[str], max_commits: int = 5) -> List[Dict]:
        """Find commits that modified the same files.
        
        Args:
            changed_files: List of file paths that changed
            max_commits: Maximum number of related commits to return
        
        Returns:
            List of related commit dictionaries
        """
        if not changed_files:
            return []
        
        related_commits = []
        seen_hashes = set()
        
        # Search through recent commits
        for commit in self.repo.iter_commits(max_count=100):
            if commit.hexsha in seen_hashes:
                continue
            
            commit_files = set(commit.stats.files.keys())
            changed_set = set(changed_files)
            
            # Check if any files overlap
            if commit_files & changed_set:
                related_commits.append({
                    "hash": commit.hexsha[:8],
                    "message": commit.message.strip(),
                    "author": commit.author.name,
                    "date": commit.committed_datetime.isoformat(),
                    "files": list(commit_files & changed_set),  # Only overlapping files
                    "stats": commit.stats.total,
                })
                seen_hashes.add(commit.hexsha)
                
                if len(related_commits) >= max_commits:
                    break
        
        return related_commits
    
    def extract_why_signals(self, current_diff: str, history: List[Dict]) -> Dict:
        """Extract signals about WHY changes were made.
        
        Analyzes patterns to infer:
        - Bug fix patterns
        - Feature addition context
        - Refactoring reasons
        - Related issue context
        
        Args:
            current_diff: Current git diff
            history: List of recent commits
        
        Returns:
            Dictionary with why signals and context
        """
        signals = {
            "is_bug_fix": False,
            "is_feature": False,
            "is_refactor": False,
            "is_docs": False,
            "related_context": [],
            "patterns": [],
        }
        
        # Analyze commit messages for patterns
        commit_messages = [c["message"].lower() for c in history]
        current_lower = current_diff.lower()
        
        # Bug fix patterns
        bug_keywords = ["fix", "bug", "error", "crash", "issue", "problem", "broken"]
        if any(keyword in msg for msg in commit_messages for keyword in bug_keywords):
            signals["is_bug_fix"] = True
            signals["patterns"].append("bug_fix")
        
        # Feature patterns
        feature_keywords = ["feat", "add", "implement", "new", "feature"]
        if any(keyword in msg for msg in commit_messages for keyword in feature_keywords):
            signals["is_feature"] = True
            signals["patterns"].append("feature")
        
        # Refactor patterns
        refactor_keywords = ["refactor", "cleanup", "improve", "optimize", "restructure"]
        if any(keyword in msg for msg in commit_messages for keyword in refactor_keywords):
            signals["is_refactor"] = True
            signals["patterns"].append("refactor")
        
        # Docs patterns
        docs_keywords = ["doc", "readme", "comment", "documentation"]
        if any(keyword in msg for msg in commit_messages for keyword in docs_keywords):
            signals["is_docs"] = True
            signals["patterns"].append("docs")
        
        # Extract related context from recent commits
        for commit in history[:3]:  # Last 3 commits
            signals["related_context"].append({
                "message": commit["message"],
                "files": commit["files"][:5],  # Limit file list
            })
        
        return signals
    
    def build_context_prompt(
        self,
        diff: str,
        context_depth: int = 3,
        include_related: bool = True,
    ) -> str:
        """Build enriched prompt with context for "why" understanding.
        
        Args:
            diff: Current git diff
            context_depth: Number of recent commits to include
            include_related: Whether to include related commits
        
        Returns:
            Enriched prompt string with context
        """
        # Get recent commits
        recent_commits = self.get_recent_commits(depth=context_depth)
        
        # Extract files from diff
        changed_files = self.git_analyzer.get_all_changes().get("files", [])
        
        # Get related commits if requested
        related_commits = []
        if include_related and changed_files:
            related_commits = self.find_related_commits(changed_files, max_commits=3)
        
        # Extract why signals
        why_signals = self.extract_why_signals(diff, recent_commits)
        
        # Build context sections
        context_parts = []
        
        # Recent commits context
        if recent_commits:
            context_parts.append("Recent commits for context:")
            for commit in recent_commits:
                context_parts.append(f"  - {commit['hash']}: {commit['message'][:100]}")
        
        # Related commits context
        if related_commits:
            context_parts.append("\nRelated commits (same files):")
            for commit in related_commits:
                context_parts.append(f"  - {commit['hash']}: {commit['message'][:100]}")
                context_parts.append(f"    Files: {', '.join(commit['files'][:3])}")
        
        # Why signals
        if why_signals["patterns"]:
            context_parts.append(f"\nDetected patterns: {', '.join(why_signals['patterns'])}")
        
        context_text = "\n".join(context_parts)
        
        return f"""<context>
{context_text}
</context>

<current_changes>
{diff}
</current_changes>"""

