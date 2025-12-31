# Project Structure

## Recommended Directory Layout

```
never-think-of-commit-message-again/
├── commitme/                     # Main package (project name: commitme)
│   ├── __init__.py
│   ├── cli.py                    # CLI entry point (typer/click)
│   ├── git_analyzer.py           # Git diff extraction and analysis
│   ├── context_analyzer.py       # ⭐ Git history context extraction (KEY DIFFERENTIATOR)
│   ├── model_manager.py          # Model download, loading, caching
│   ├── prompt_engineer.py        # "Why-aware" prompt templates
│   ├── message_generator.py      # LLM inference and message generation
│   ├── formatter.py              # Commit message formatting (conventions)
│   ├── config.py                 # Configuration management
│   └── utils.py                  # Helper functions
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── test_git_analyzer.py
│   ├── test_message_generator.py
│   ├── test_formatter.py
│   ├── fixtures/                 # Test git repos and diffs
│   │   ├── sample_diffs/
│   │   └── test_repos/
│   └── test_models.py            # Model evaluation scripts
│
├── scripts/                      # Utility scripts
│   ├── evaluate_models.py       # Model comparison script
│   ├── download_models.py       # Model download utility
│   └── benchmark.py             # Performance benchmarking
│
├── docs/                         # Documentation
│   ├── README.md
│   ├── USAGE.md
│   ├── INSTALLATION.md
│   └── EXAMPLES.md
│
├── examples/                     # Example usage
│   ├── basic_usage.py
│   └── advanced_config.py
│
├── .github/                      # GitHub workflows
│   └── workflows/
│       ├── ci.yml
│       └── release.yml
│
├── pyproject.toml               # Modern Python project config
├── setup.py                     # Package setup (if needed)
├── requirements.txt             # Dependencies
├── requirements-dev.txt         # Dev dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## Key Files Explained

### `commitme/cli.py`
Main CLI interface using Typer:
```python
import typer
from commitme.git_analyzer import analyze_changes
from commitme.context_analyzer import extract_context
from commitme.message_generator import generate_message

app = typer.Typer()

@app.command()
def main(
    since: str = typer.Option(None, "--since", help="Time range"),
    from_commit: str = typer.Option(None, "--from"),
    to_commit: str = typer.Option(None, "--to"),
    context_depth: int = typer.Option(3, "--context-depth", help="Number of commits to analyze for 'why'"),
    preview: bool = typer.Option(False, "--preview"),
    edit: bool = typer.Option(False, "--edit"),
):
    # Main logic with context awareness
    pass
```

### `commitme/git_analyzer.py`
Git operations and diff analysis:
```python
from git import Repo
from typing import List, Dict

class GitAnalyzer:
    def get_changes(self, since=None, from_commit=None, to_commit=None) -> Dict:
        """Extract and parse git changes"""
        pass
    
    def format_diff_for_llm(self, changes: Dict) -> str:
        """Format diff in LLM-friendly format"""
        pass
```

### `commitme/context_analyzer.py` ⭐ KEY DIFFERENTIATOR
Git history context extraction for "why" understanding:
```python
from git import Repo
from typing import List, Dict, Optional

class ContextAnalyzer:
    """Extracts context from git history to understand WHY changes were made"""
    
    def __init__(self, repo: Repo):
        self.repo = repo
    
    def get_recent_commits(self, depth: int = 3) -> List[Dict]:
        """Get last N commits for context"""
        pass
    
    def find_related_commits(self, changed_files: List[str]) -> List[Dict]:
        """Find commits that modified the same files"""
        pass
    
    def extract_why_signals(self, current_diff: str, history: List[Dict]) -> Dict:
        """Extract signals about WHY changes were made:
        - Bug fix patterns
        - Feature addition context
        - Refactoring reasons
        - Related issue context
        """
        pass
    
    def build_context_prompt(self, diff: str, context: Dict) -> str:
        """Build enriched prompt with context for "why" understanding"""
        pass
```

### `commitme/model_manager.py`
Model lifecycle management:
```python
from pathlib import Path
from llama_cpp import Llama

class ModelManager:
    def __init__(self, model_name: str = "phi-3-mini-1.3b-q4_k_m"):
        self.model_cache = Path.home() / ".commitme" / "models"
        self.model_name = model_name
    
    def ensure_model(self):
        """Download model if not exists"""
        pass
    
    def load_model(self) -> Llama:
        """Load model into memory"""
        pass
```

### `commitme/message_generator.py`
LLM inference with context:
```python
from commitme.model_manager import ModelManager
from commitme.prompt_engineer import build_why_aware_prompt
from commitme.context_analyzer import ContextAnalyzer

class MessageGenerator:
    def __init__(self):
        self.model_manager = ModelManager()
        self.model = self.model_manager.load_model()
        self.context_analyzer = ContextAnalyzer()
    
    def generate(self, diff: str, context: Dict = None) -> str:
        """Generate commit message from diff with context for 'why' understanding"""
        prompt = build_why_aware_prompt(diff, context)
        response = self.model(prompt, max_tokens=150, temperature=0.7)
        return self._extract_message(response)
```

### `commitgen/formatter.py`
Message formatting and validation:
```python
from enum import Enum

class CommitConvention(Enum):
    CONVENTIONAL = "conventional"
    SIMPLE = "simple"
    CUSTOM = "custom"

class MessageFormatter:
    def format(self, message: str, convention: CommitConvention) -> str:
        """Format message according to convention"""
        pass
    
    def validate(self, message: str) -> bool:
        """Validate message format"""
        pass
```

## Dependencies (`requirements.txt`)

```
# Core dependencies
gitpython>=3.1.40
llama-cpp-python>=0.2.0
typer>=0.9.0
pydantic>=2.0.0
pydantic-settings>=2.0.0
toml>=0.10.2

# Optional but recommended
rich>=13.0.0          # Beautiful terminal output
tqdm>=4.66.0          # Progress bars
huggingface-hub>=0.19.0  # Model downloading
```

## Development Dependencies (`requirements-dev.txt`)

```
pytest>=7.4.0
pytest-cov>=4.1.0
black>=23.0.0
ruff>=0.1.0
mypy>=1.5.0
```

## Configuration (`pyproject.toml`)

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "commitme"
version = "0.1.0"
description = "AI-powered commit message generator that explains WHY, not just WHAT. Local-first, privacy-focused."
readme = "README.md"
requires-python = ">=3.9"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "your.email@example.com"}
]
keywords = ["git", "commit", "llm", "ai", "cli"]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

[project.scripts]
commitme = "commitme.cli:app"

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "black>=23.0.0",
    "ruff>=0.1.0",
    "mypy>=1.5.0",
]

[tool.black]
line-length = 100
target-version = ['py39']

[tool.ruff]
line-length = 100
target-version = "py39"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
```

## Entry Point

The CLI will be accessible via:
```bash
# After installation
commitme --help
commitme --since "2 hours ago"
commitme --context-depth 5  # Analyze last 5 commits for "why"
```

## Model Storage

Models will be stored in:
- **Linux/macOS**: `~/.commitme/models/`
- **Windows**: `%USERPROFILE%\.commitme\models\`

This keeps user data separate from the package and allows model caching.

