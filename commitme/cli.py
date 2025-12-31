"""CLI interface for CommitMe."""

import typer
from pathlib import Path
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from commitme.git_analyzer import GitAnalyzer
from commitme.message_generator import MessageGenerator
from commitme.config import get_config

app = typer.Typer(help="CommitMe - AI-powered commit message generator that explains WHY, not just WHAT")
console = Console()


@app.command()
def generate(
    since: Optional[str] = typer.Option(None, "--since", help="Time range (e.g., '2 hours ago')"),
    from_commit: Optional[str] = typer.Option(None, "--from", help="Starting commit"),
    to_commit: Optional[str] = typer.Option("HEAD", "--to", help="Ending commit"),
    context_depth: int = typer.Option(3, "--context-depth", help="Number of commits to analyze for 'why'"),
    preview: bool = typer.Option(False, "--preview", help="Preview message without applying"),
    edit: bool = typer.Option(False, "--edit", help="Edit message before finalizing"),
    model: Optional[str] = typer.Option(None, "--model", help="Model name or path"),
):
    """Generate a commit message from git changes."""
    try:
        # Initialize components
        git_analyzer = GitAnalyzer()
        generator = MessageGenerator(model_name=model)
        
        # Get changes
        if since:
            changes = git_analyzer.get_changes_since(since)
        elif from_commit:
            changes = git_analyzer.get_changes_between(from_commit, to_commit)
        else:
            # Default: staged changes, fallback to all
            staged = git_analyzer.get_staged_changes()
            if staged["diff"]:
                changes = staged
            else:
                changes = git_analyzer.get_all_changes()
        
        if not changes["diff"]:
            console.print("❌ No changes detected. Stage some files or specify a commit range.", style="red")
            raise typer.Exit(1)
        
        # Generate message
        diff = git_analyzer.format_diff_for_llm(changes)
        message = generator.generate(
            diff=diff,
            context_depth=context_depth,
            git_analyzer=git_analyzer,
        )
        
        # Display message
        console.print("\n" + "="*60, style="cyan")
        console.print(Panel(message, title="Generated Commit Message", border_style="green"))
        console.print("="*60 + "\n", style="cyan")
        
        # Preview mode
        if preview:
            console.print("Preview mode - message not applied.", style="yellow")
            return
        
        # Edit mode (simple implementation)
        if edit:
            console.print("Edit mode - modify the message above and save to .git/COMMIT_EDITMSG", style="yellow")
            return
        
        # Write to git commit message file
        git_dir = Path(git_analyzer.repo_path) / ".git"
        commit_msg_file = git_dir / "COMMIT_EDITMSG"
        
        if commit_msg_file.parent.exists():
            commit_msg_file.write_text(message, encoding="utf-8")
            console.print(f"✅ Commit message written to {commit_msg_file}", style="green")
            console.print("Run: git commit -F .git/COMMIT_EDITMSG", style="cyan")
        else:
            console.print("Message:", style="bold")
            console.print(message)
    
    except Exception as e:
        console.print(f"❌ Error: {e}", style="red")
        raise typer.Exit(1)


@app.command()
def setup():
    """Set up CommitMe (download models, configure)."""
    console.print("🚀 Setting up CommitMe...", style="cyan")
    
    config = get_config()
    console.print(f"Model cache: {config.model_cache_dir}", style="cyan")
    console.print(f"Fine-tune output: {config.fine_tune_output_dir}", style="cyan")
    
    console.print("\nTo fine-tune the model, run:", style="yellow")
    console.print("  1. python scripts/prepare_finetuning_data.py", style="cyan")
    console.print("  2. python scripts/finetune_phi3.py", style="cyan")


if __name__ == "__main__":
    app()

