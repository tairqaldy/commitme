# CommitMe - AI-Powered Commit Message Generator

> **Understand the 'why', not just the 'what'**

**CommitMe** is the only AI commit tool that explains **WHY** changes were made, not just **WHAT** changed. Built for developers who care about context, privacy, and quality.

🌐 **Website**: [commitme.tech](https://commitme.tech)

## Overview

**CommitMe** is a lightweight, local-first CLI tool that automatically generates high-quality commit messages from your git changes using a fine-tuned local LLM. Unlike other tools, CommitMe analyzes git history and context to understand the **reasoning** behind changes.

**Key Differentiator**: While tools like aicommits only describe what changed, CommitMe explains **why** the changes were made by analyzing git history, related commits, and project patterns.

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/commitme.git
cd commitme

# Install dependencies
pip install -r requirements.txt

# Fine-tune the model (first time setup)
python scripts/prepare_finetuning_data.py
python scripts/finetune_phi3.py

# Install the package
pip install -e .
```

### Usage

```bash
# Generate message for staged changes (with context)
commitme generate

# Generate for time range
commitme generate --since "2 hours ago"

# Use more context (analyze last 5 commits for "why")
commitme generate --context-depth 5

# Preview before applying
commitme generate --preview
```

### Example Output

**aicommits (typical output):**
```
fix: update authentication logic
```

**CommitMe (context-aware output):**
```
fix(auth): prevent null pointer in token validation

The previous commit introduced token validation but didn't handle null tokens
from expired sessions. This fix adds null checks to prevent crashes when
validating expired tokens.
```

## Fine-Tuning

CommitMe uses a fine-tuned Phi-3 Mini 1.3B model trained on the [commitpackmeta dataset](https://huggingface.co/datasets/bigcode/commitpackmeta) (76.7M commits).

### Prepare Data

```bash
python scripts/prepare_finetuning_data.py \
    --dataset bigcode/commitpackmeta \
    --output-dir data/finetuning \
    --max-samples 100000
```

### Fine-Tune Model

```bash
python scripts/finetune_phi3.py \
    --model-name microsoft/Phi-3-mini-4k-instruct \
    --train-file data/finetuning/train.jsonl \
    --val-file data/finetuning/val.jsonl \
    --output-dir models/phi3-commitme \
    --batch-size 4 \
    --num-epochs 3
```

## Architecture

```
CLI Interface (commitme)
    ↓
Context-Aware Git Analyzer ⭐
    ├─ Current diff analysis
    ├─ Git history context (last N commits)
    ├─ Related commits detection
    └─ File relationship analysis
    ↓
Context Enricher ⭐
    ├─ Extract "why" signals
    ├─ Pattern recognition
    └─ Build enriched prompt
    ↓
Fine-Tuned LLM Engine (Local)
    ├─ Phi-3 Mini 1.3B (fine-tuned)
    ├─ "Why-aware" prompts
    └─ Inference with context
    ↓
Message Formatter
    ├─ Conventional Commits
    └─ Ensure "why" included
    ↓
Output Handler
```

## Features

### MVP (v1.0)

- [x] Project structure and dependencies
- [x] Fine-tuning pipeline for Phi-3 Mini
- [x] Context-aware git history analysis ⭐
- [x] "Why-aware" prompt engineering ⭐
- [x] Git diff analysis with context
- [x] Local LLM integration
- [x] Conventional Commits support
- [x] CLI interface
- [ ] Model auto-download
- [ ] GGUF conversion for llama.cpp

## Competitive Advantage

| Feature | aicommits | Ollama Solutions | **CommitMe** |
|---------|-----------|------------------|--------------|
| **Local Processing** | ❌ | ✅ | ✅ |
| **No API Keys** | ❌ | ✅ | ✅ |
| **Explains "Why"** | ❌ | ❌ | ✅ **KEY DIFFERENTIATOR** |
| **Git History Context** | ❌ | ❌ | ✅ |
| **Zero Cost** | ❌ | ✅ | ✅ |
| **Easy Installation** | ✅ | ❌ | ✅ |
| **Fine-Tuned for Commits** | ❌ | ❌ | ✅ |

## Development

### Project Structure

```
commitme/
├── commitme/              # Main package
│   ├── cli.py            # CLI interface
│   ├── git_analyzer.py   # Git diff extraction
│   ├── context_analyzer.py # ⭐ Context analysis (KEY DIFFERENTIATOR)
│   ├── model_manager.py  # Model management
│   ├── prompt_engineer.py # "Why-aware" prompts
│   ├── message_generator.py # LLM inference
│   └── config.py          # Configuration
├── scripts/               # Utility scripts
│   ├── prepare_finetuning_data.py
│   ├── finetune_phi3.py
│   └── convert_to_gguf.py
└── tests/                 # Test suite
```

### Running Tests

```bash
pytest tests/
```

## License

MIT

---

**Status**: 🚀 Ready for fine-tuning and testing!
