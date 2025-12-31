"""Git diff extraction and analysis."""

from typing import Dict, List, Optional
from datetime import datetime, timedelta
from git import Repo, Diff
from pathlib import Path


class GitAnalyzer:
    """Analyzes git repository changes."""
    
    def __init__(self, repo_path: Optional[Path] = None):
        """Initialize git analyzer.
        
        Args:
            repo_path: Path to git repository. If None, uses current directory.
        """
        if repo_path is None:
            repo_path = Path.cwd()
        
        self.repo = Repo(repo_path)
        if not self.repo.bare:
            self.repo_path = Path(self.repo.working_dir)
        else:
            raise ValueError(f"Not a valid git repository: {repo_path}")
    
    def get_staged_changes(self) -> Dict:
        """Get staged changes.
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        diff_index = self.repo.index.diff("HEAD")
        return self._process_diff(diff_index, "staged")
    
    def get_unstaged_changes(self) -> Dict:
        """Get unstaged changes.
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        diff_index = self.repo.index.diff(None)
        return self._process_diff(diff_index, "unstaged")
    
    def get_all_changes(self) -> Dict:
        """Get both staged and unstaged changes.
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        staged = self.get_staged_changes()
        unstaged = self.get_unstaged_changes()
        
        return {
            "diff": staged["diff"] + "\n" + unstaged["diff"],
            "files": list(set(staged["files"] + unstaged["files"])),
            "status": "mixed" if staged["files"] and unstaged["files"] else (
                "staged" if staged["files"] else "unstaged"
            ),
            "stats": {
                "added": staged["stats"]["added"] + unstaged["stats"]["added"],
                "deleted": staged["stats"]["deleted"] + unstaged["stats"]["deleted"],
                "modified": staged["stats"]["modified"] + unstaged["stats"]["modified"],
            },
        }
    
    def get_changes_since(self, since: str) -> Dict:
        """Get changes since a time period.
        
        Args:
            since: Time period (e.g., "2 hours ago", "1 day ago")
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        # Parse time period (simple implementation)
        now = datetime.now()
        if "hour" in since.lower():
            hours = int(since.split()[0])
            since_time = now - timedelta(hours=hours)
        elif "day" in since.lower():
            days = int(since.split()[0])
            since_time = now - timedelta(days=days)
        else:
            raise ValueError(f"Unsupported time format: {since}")
        
        # Get commits since time
        commits = list(self.repo.iter_commits(since=since_time.isoformat()))
        
        if not commits:
            return {
                "diff": "",
                "files": [],
                "status": "no_changes",
                "stats": {"added": 0, "deleted": 0, "modified": 0},
            }
        
        # Get diff from oldest to newest
        oldest_commit = commits[-1]
        newest_commit = commits[0]
        
        diff = self.repo.git.diff(f"{oldest_commit.parents[0].hexsha}..{newest_commit.hexsha}")
        
        return {
            "diff": diff,
            "files": list(set(newest_commit.stats.files.keys())),
            "status": "committed",
            "stats": newest_commit.stats.total,
        }
    
    def get_changes_between(self, from_commit: str, to_commit: str = "HEAD") -> Dict:
        """Get changes between two commits.
        
        Args:
            from_commit: Starting commit (can be commit hash, branch, tag, or HEAD~N)
            to_commit: Ending commit (default: HEAD)
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        diff = self.repo.git.diff(f"{from_commit}..{to_commit}")
        
        # Get file list
        from_commit_obj = self.repo.commit(from_commit)
        to_commit_obj = self.repo.commit(to_commit)
        
        files = list(set(to_commit_obj.stats.files.keys()))
        
        return {
            "diff": diff,
            "files": files,
            "status": "committed",
            "stats": to_commit_obj.stats.total,
        }
    
    def _process_diff(self, diff_index: List[Diff], status: str) -> Dict:
        """Process git diff index.
        
        Args:
            diff_index: List of git Diff objects
            status: Status of changes (staged, unstaged, etc.)
        
        Returns:
            Dictionary with diff, files, and metadata
        """
        if not diff_index:
            return {
                "diff": "",
                "files": [],
                "status": status,
                "stats": {"added": 0, "deleted": 0, "modified": 0},
            }
        
        diff_text = ""
        files = []
        stats = {"added": 0, "deleted": 0, "modified": 0}
        
        for diff in diff_index:
            # Get file paths
            if diff.a_path:
                files.append(diff.a_path)
            if diff.b_path and diff.b_path != diff.a_path:
                files.append(diff.b_path)
            
            # Get diff text
            try:
                diff_text += diff.diff.decode("utf-8", errors="ignore") + "\n"
            except:
                diff_text += str(diff) + "\n"
            
            # Update stats
            if diff.new_file:
                stats["added"] += 1
            elif diff.deleted_file:
                stats["deleted"] += 1
            else:
                stats["modified"] += 1
        
        return {
            "diff": diff_text.strip(),
            "files": list(set(files)),
            "status": status,
            "stats": stats,
        }
    
    def format_diff_for_llm(self, changes: Dict) -> str:
        """Format diff in LLM-friendly format.
        
        Args:
            changes: Dictionary from get_*_changes methods
        
        Returns:
            Formatted diff string
        """
        diff = changes.get("diff", "")
        files = changes.get("files", [])
        
        if not diff:
            return "No changes detected."
        
        # Add file summary
        file_summary = f"Changed files ({len(files)}): {', '.join(files[:10])}"
        if len(files) > 10:
            file_summary += f" and {len(files) - 10} more"
        
        return f"{file_summary}\n\n{diff}"

