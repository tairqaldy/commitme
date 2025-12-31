# CommitMe - AI-Powered Commit Message Generator

> **Understand the 'why', not just the 'what'**

**CommitMe** is the only AI commit tool that explains **WHY** changes were made, not just **WHAT** changed. Built for developers who care about context, privacy, and quality.

🌐 **Website**: [commitme.tech](https://commitme.tech)

## Overview

**CommitMe** is a lightweight, local-first CLI tool that automatically generates high-quality commit messages from your git changes using a small, local LLM. Unlike other tools, CommitMe analyzes git history and context to understand the **reasoning** behind changes.

**Key Differentiator**: While tools like aicommits only describe what changed, CommitMe explains **why** the changes were made by analyzing git history, related commits, and project patterns.

## Problem We're Solving

- **Time Waste**: Developers spend ~10 minutes crafting commit messages
- **Inconsistency**: Commit messages vary in quality and format
- **Context Switching**: Breaking flow to write commit messages
- **Standards**: Hard to maintain Conventional Commits or other conventions
- **The "Why" Problem**: Existing AI tools only describe "what" changed, not "why"

> *"I mean please don't use AI to generate commit messages because it will only tell you what changed without saying why. Or worse, it'll guess or make the reason up."* - Reddit User Feedback

## Solution - Why CommitMe Wins

### vs. aicommits & Other Cloud Tools

- ✅ **100% Local**: No API keys, no cloud, no data leaves your machine
- ✅ **Zero Cost**: Free forever, no API usage limits
- ✅ **Privacy First**: Your code never leaves your machine
- ✅ **Context-Aware**: Analyzes git history to understand "why"
- ✅ **"Why" Focus**: Explains reasoning, not just what changed

### Core Features

- ✅ Generates messages in <5 seconds
- ✅ Works entirely offline (no API calls)
- ✅ Supports Conventional Commits format
- ✅ Easy installation (`pip install commitme`)
- ✅ Cross-platform (Windows, macOS, Linux)
- ✅ **Understands project context and patterns**

## Project Status

🚧 **Planning Phase** - PRD and architecture defined

### Documentation

- **[PRD.md](./PRD.md)** - Complete Product Requirements Document
- **[MODEL_EVALUATION.md](./MODEL_EVALUATION.md)** - LLM model selection and evaluation
- **[PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md)** - Technical architecture and structure

## Quick Start (Planned)

```bash
# Install
pip install commitme

# Generate message for staged changes (with context)
commitme

# Generate for time range
commitme --since "2 hours ago"

# Use more context (analyze last 5 commits for "why")
commitme --context-depth 5

# Preview before applying
commitme --preview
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

## Technology Choices

### Why Python?

- ✅ Excellent git libraries (`GitPython`)
- ✅ Strong LLM ecosystem (`llama.cpp`, `transformers`)
- ✅ Easy CLI creation (`typer`)
- ✅ Simple distribution (`pip`)
- ✅ Cross-platform support

### Recommended LLM Models

1. **Phi-3 Mini 1.3B** (Primary candidate)

   - MIT license
   - Excellent code understanding
   - ~1GB quantized
2. **Llama 3.2 1B** (Alternative)

   - Great instruction following
   - ~1.2GB quantized
   - Meta license

See [MODEL_EVALUATION.md](./MODEL_EVALUATION.md) for detailed comparison.

## Architecture - Context-Aware Design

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
LLM Engine (Local)
    ├─ "Why-aware" prompts
    └─ Inference with context
    ↓
Message Formatter
    ├─ Conventional Commits
    └─ Ensure "why" included
    ↓
Output Handler
```

**Key Difference**: Other tools only see the current diff. CommitMe analyzes git history to understand context and reasoning.

## Features (Planned)

### MVP (v1.0)

- [X] PRD and architecture design
- [X] Competitive analysis and differentiation strategy
- [ ] Context-aware git history analysis ⭐
- [ ] "Why-aware" prompt engineering ⭐
- [ ] Git diff analysis with context
- [ ] Local LLM integration
- [ ] Conventional Commits support
- [ ] CLI interface
- [ ] Model auto-download

### Future (v2.0+)

- [ ] Interactive mode with multiple suggestions
- [ ] Learning from user edits
- [ ] Git hook integration
- [ ] Custom templates
- [ ] Team model fine-tuning

## Development Roadmap

1. **Phase 1: Model Evaluation** ⏳

   - Test 2-3 candidate models
   - Evaluate quality and speed
   - Select best model
2. **Phase 2: Core Implementation** 📝

   - Git diff extraction
   - LLM integration
   - Message generation
   - CLI interface
3. **Phase 3: Polish & Distribution** 🚀

   - Testing and refinement
   - Documentation
   - PyPI packaging
   - User feedback

## Contributing

This project is in early planning. Contributions welcome once we move to implementation!

## License

TBD (likely MIT)

---

**Status**: Planning complete with competitive differentiation strategy 🎯

## Competitive Advantage

| Feature                       | aicommits | Ollama Solutions | **CommitMe**             |
| ----------------------------- | --------- | ---------------- | ------------------------------ |
| **Local Processing**    | ❌        | ✅               | ✅                             |
| **No API Keys**         | ❌        | ✅               | ✅                             |
| **Explains "Why"**      | ❌        | ❌               | ✅**KEY DIFFERENTIATOR** |
| **Git History Context** | ❌        | ❌               | ✅                             |
| **Zero Cost**           | ❌        | ✅               | ✅                             |
| **Easy Installation**   | ✅        | ❌               | ✅                             |
| **Privacy**             | ❌        | ✅               | ✅                             |

**Ready to win users by solving the exact problem Reddit users complained about!** 🚀
