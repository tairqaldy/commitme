# Product Requirements Document: CommitMe

> **Project Name**: CommitMe  
> **Domain**: commitme.tech  
> **Tagline**: "Understand the 'why', not just the 'what'"

## 1. Problem Statement

**Current Pain Point:**
Developers spend approximately 10 minutes per push session crafting commit messages. This time is spent:
- Reviewing git diff/changes
- Summarizing multiple file changes
- Writing clear, conventional commit messages
- Ensuring consistency with project standards
- **Most critically: Explaining WHY changes were made, not just WHAT changed**

**The Core Problem with Existing Solutions:**
> *"I mean please don't use AI to generate commit messages because it will only tell you what changed without saying why. Or worse, it'll guess or make the reason up. The git commit message needs to tell people (even your future self) why you made those changes."* - Reddit User Feedback

**Impact:**
- Reduces developer productivity
- Creates friction in the development workflow
- Leads to inconsistent or poor-quality commit messages
- Interrupts coding flow
- **Existing AI tools fail to capture context and reasoning behind changes**

## 2. Product Vision

**CommitMe** is a lightweight, local-first CLI tool that automatically generates high-quality, conventional commit messages that explain **WHY** changes were made, not just **WHAT** changed. Unlike existing solutions, CommitMe uses git history and context to understand the reasoning behind changes.

**Core Differentiators:**
- 🎯 **Context-Aware**: Analyzes git history, related commits, and file context to understand "why"
- 🔒 **100% Local**: No API keys, no cloud, no data leaves your machine
- ⚡ **Fast**: Generate messages in <5 seconds
- 🧠 **Intelligent**: Understands project patterns and developer intent
- 🎨 **Customizable**: Supports different commit message conventions (Conventional Commits, etc.)
- 💰 **Free Forever**: No API costs, no usage limits

## 3. Goals & Objectives

### Primary Goals
1. **Reduce commit message creation time from 10 minutes to <30 seconds**
2. **Generate commit messages that explain WHY, not just WHAT** (key differentiator)
3. **Zero external API dependencies** (fully local, no cloud)
4. **Support multiple commit message conventions**
5. **Beat existing solutions** (aicommits, etc.) on quality and privacy

### Success Metrics
- Time saved per commit: >9 minutes
- User adoption: Easy installation and first successful use
- Message quality: 80%+ of generated messages require minimal/no editing
- Performance: Message generation in <5 seconds on average hardware

## 4. User Personas

### Primary Persona: Solo Developer / Small Team
- **Needs**: Quick, consistent commit messages without context switching
- **Tech Comfort**: Moderate to high
- **Workflow**: Uses git CLI regularly, prefers terminal-based tools

### Secondary Persona: Team Lead
- **Needs**: Enforce commit message standards across team
- **Tech Comfort**: High
- **Workflow**: Reviews PRs, maintains code quality standards

## 5. Competitive Analysis

### Existing Solutions & Their Limitations

#### 1. **aicommits** (GitHub: Nutlope/aicommits)
- ❌ **Cloud-based**: Requires API keys (OpenAI, Anthropic)
- ❌ **Cost**: API usage charges per commit
- ❌ **Privacy**: Code sent to external APIs
- ❌ **Context-limited**: Only analyzes current diff, no history
- ❌ **"What" focused**: Doesn't explain "why" changes were made

#### 2. **gh-commit** (GitHub CLI extension)
- ❌ **API keys required**: Cloud-based
- ❌ **GitHub-only**: Limited to GitHub ecosystem
- ❌ **No local processing**: All data in cloud

#### 3. **Codemetrics.ai**
- ❌ **Cloud-only**: No local option
- ❌ **Summarizes existing commits**: Doesn't generate new ones
- ❌ **API-based**: Requires external services

#### 4. **Ollama-based solutions** (Reddit discussions)
- ✅ Local processing
- ❌ **"What" only**: Users complain about lack of "why"
- ❌ **No context awareness**: Doesn't use git history
- ❌ **Manual setup**: Requires Ollama installation

### CommitMe's Competitive Advantages

| Feature | aicommits | Ollama Solutions | **CommitMe** |
|---------|-----------|------------------|--------------|
| **Local Processing** | ❌ | ✅ | ✅ |
| **No API Keys** | ❌ | ✅ | ✅ |
| **Explains "Why"** | ❌ | ❌ | ✅ **KEY DIFFERENTIATOR** |
| **Git History Context** | ❌ | ❌ | ✅ |
| **Zero Cost** | ❌ | ✅ | ✅ |
| **Easy Installation** | ✅ | ❌ | ✅ |
| **Privacy** | ❌ | ✅ | ✅ |

## 6. Core Features

### MVP Features (v1.0) - "Why-Aware" Generation

1. **Context-Aware Git Analysis** ⭐ **KEY DIFFERENTIATOR**
   - Analyze changes between commits or time ranges
   - **Extract git history context**: Related commits, branch context
   - **File relationship analysis**: Understand which files changed together and why
   - **Pattern recognition**: Learn from project's commit history patterns
   - Support staged, unstaged, and committed changes
   - Parse file additions, deletions, modifications

2. **Intelligent Commit Message Generation**
   - Generate messages using local LLM with context awareness
   - **Explain WHY changes were made** (not just what changed)
   - Support Conventional Commits format (feat, fix, docs, etc.)
   - Include scope, description, and reasoning
   - **Multi-part messages**: Subject + body explaining context

3. **CLI Interface**
   - Simple command: `commitme` (project name)
   - Options for time range, commit range, or current changes
   - Preview before applying
   - Edit capability before finalizing
   - Interactive mode with multiple suggestions

4. **Model Management**
   - Auto-download model on first use
   - Model caching and version management
   - Support for multiple model sizes (small/medium/large)

### Future Enhancements (v2.0+)
- **Learning from user edits**: Fine-tune on user's commit history
- **Git hook integration**: Auto-generate on `git commit`
- **Issue tracker integration**: Link to GitHub Issues, JIRA, etc.
- **Multi-language support**: Better understanding of different codebases
- **Custom templates and rules**: Project-specific conventions
- **Team model fine-tuning**: Shared models for team consistency
- **Commit message review**: Analyze and improve existing commit messages

## 7. Technical Architecture

### Technology Stack Recommendation: **Python**

**Why Python:**
- ✅ Excellent git libraries (`GitPython`, `dulwich`)
- ✅ Strong LLM ecosystem (`llama.cpp`, `transformers`, `ollama`)
- ✅ Easy CLI creation (`click`, `argparse`, `typer`)
- ✅ Cross-platform support
- ✅ Simple distribution (`pip`, `pyinstaller`)
- ✅ Large community and resources

**Alternative Consideration:**
- **Go**: Faster, single binary, but less LLM ecosystem support
- **Rust**: Fastest, but steeper learning curve and smaller LLM ecosystem
- **Node.js**: Good ecosystem, but Python better for ML/AI workloads

### Architecture Components

```
┌─────────────────────────────────────────┐
│         CLI Interface (typer)           │
│              commitme                   │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│      Context-Aware Git Analyzer ⭐      │
│  - Extract changes (files, hunks)       │
│  - Analyze git history (last N commits) │
│  - Find related commits                  │
│  - Detect file relationships            │
│  - Extract branch context                │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│      Context Enricher ⭐                │
│  - Build context from history           │
│  - Identify patterns (bug fixes, etc.)  │
│  - Extract "why" signals                │
│  - Format enriched diff for LLM         │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│      LLM Engine                         │
│  - Model loader (llama.cpp)            │
│  - "Why-aware" prompt template ⭐       │
│  - Inference with context               │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│      Message Formatter                  │
│  - Apply convention (Conventional)     │
│  - Validate format                      │
│  - Ensure "why" is included             │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│      Output Handler                     │
│  - Preview in terminal                  │
│  - Write to file or stdout              │
│  - Optional git integration             │
└─────────────────────────────────────────┘
```

### Dependencies
- **Git Operations**: `GitPython` or `dulwich`
- **LLM Runtime**: `llama-cpp-python` (for GGUF models) or `ollama` Python client
- **CLI Framework**: `typer` (modern, type-safe) or `click`
- **Config Management**: `pydantic` + `toml` or `yaml`
- **Model Download**: `huggingface-hub` or direct download

## 8. LLM Model Selection Criteria

### Requirements
1. **Size**: <4GB (for accessibility on average hardware)
2. **Speed**: <5 seconds inference on CPU (no GPU required)
3. **Quality**: Good at summarization and following instructions
4. **Format**: GGUF format (for llama.cpp) or compatible
5. **License**: Permissive (MIT, Apache) for distribution

### Recommended Models (to evaluate)

#### Option 1: Llama 3.2 1B/3B (Quantized)
- **Size**: ~1-2GB (Q4_K_M quantization)
- **Speed**: Very fast on CPU
- **Quality**: Good instruction following
- **License**: Meta License (commercial use allowed)
- **Format**: GGUF via llama.cpp

#### Option 2: Phi-3 Mini (1.3B/3.8B)
- **Size**: ~1-2GB (quantized)
- **Speed**: Very fast
- **Quality**: Excellent for code understanding
- **License**: MIT
- **Format**: GGUF or ONNX

#### Option 3: Qwen2.5 0.5B/1.5B
- **Size**: ~0.5-1GB (quantized)
- **Speed**: Extremely fast
- **Quality**: Good for simple tasks
- **License**: Apache 2.0
- **Format**: GGUF

#### Option 4: Gemma 2B
- **Size**: ~1.5GB (quantized)
- **Speed**: Fast
- **Quality**: Good instruction following
- **License**: Gemma Terms (permissive)
- **Format**: GGUF

### Evaluation Process
1. Test each model with sample git diffs
2. Measure inference time
3. Evaluate message quality (clarity, convention adherence)
4. Test on different hardware (CPU-only)
5. Check model download size and caching

## 9. User Experience Flow

### Basic Usage
```bash
# Generate message for staged changes (with context)
$ commitme

# Generate for specific time range
$ commitme --since "2 hours ago"

# Generate for commit range
$ commitme --from HEAD~3 --to HEAD

# Preview without applying
$ commitme --preview

# Edit before finalizing
$ commitme --edit

# Use more context (analyze last 5 commits for "why")
$ commitme --context-depth 5
```

### First-Time Experience
1. User installs: `pip install commitme` or `brew install commitme`
2. First run: Tool detects no model, prompts to download
3. Model download: Shows progress, caches locally (~1-2GB)
4. Ready to use: Generates first context-aware commit message

### Workflow Integration
```bash
# Option 1: Manual (recommended for MVP)
$ git add .
$ commitme > .git/COMMIT_EDITMSG
$ git commit -F .git/COMMIT_EDITMSG

# Option 2: Direct integration
$ git add .
$ git commit -m "$(commitme)"

# Option 3: Interactive (v1.1+)
$ commitme --interactive  # Shows multiple options with "why" explanations

# Option 4: Git hook (v2.0+)
$ git add .
$ git commit  # Auto-generates message with context
```

## 10. Installation & Distribution

### Distribution Methods
1. **PyPI Package** (Primary)
   - `pip install commitme`
   - Includes model downloader
   - Cross-platform
   - Website: commitme.tech

2. **Homebrew** (macOS/Linux)
   - `brew install commitme`
   - Pre-built binaries

3. **Standalone Binary** (via PyInstaller)
   - Single executable
   - No Python installation required
   - Larger download size

4. **Docker** (Optional)
   - For consistent environments
   - Less critical for CLI tool

### Model Distribution
- **Hugging Face Hub**: Primary source
- **Direct Download**: Fallback with progress bar
- **Caching**: Store in `~/.commitme/models/`
- **Versioning**: Track model versions, allow updates

## 11. Configuration

### Config File (`~/.commitme/config.toml`)
```toml
[model]
name = "llama-3.2-1b-instruct-q4_k_m"
path = "~/.commitgen/models/"
provider = "llama.cpp"  # or "ollama"

[generation]
convention = "conventional"  # conventional, simple, custom
max_length = 72
include_scope = true
temperature = 0.7

[git]
auto_stage = false
default_range = "staged"  # staged, unstaged, all, time_range
context_depth = 3  # Number of previous commits to analyze for "why"
```

## 12. Prompt Engineering - "Why-Aware" Prompts ⭐

### Core Philosophy
**The prompt must emphasize understanding WHY changes were made, not just WHAT changed.**

### Base Prompt Template (Context-Aware)
```
You are an expert at writing git commit messages following the Conventional Commits specification.

Your task is to understand WHY the changes were made, not just WHAT changed. A good commit message explains the reasoning and context behind the changes.

<recent_commits>
{git_history_context}
</recent_commits>

<current_changes>
{git_diff}
</current_changes>

<file_context>
{file_relationships}
</file_context>

Rules:
1. Use Conventional Commits format: <type>(<scope>): <description>
2. Types: feat, fix, docs, style, refactor, test, chore, perf
3. Subject line: Keep under 50 characters, be concise
4. Body (if needed): Explain WHY the change was made
5. **CRITICAL**: Focus on the REASONING behind changes:
   - Why was this bug fix necessary?
   - What problem does this feature solve?
   - Why was this refactoring needed?
   - What context led to this change?
6. Use the git history context to infer the "why"
7. If context suggests a bug fix, explain what bug was fixed
8. If context suggests a feature, explain what problem it solves

Generate a commit message with:
- Subject: <type>(<scope>): <description>
- Body (optional): Explanation of WHY, if not clear from subject

Example good message:
fix(auth): prevent null pointer in token validation

The previous commit introduced token validation but didn't handle null tokens
from expired sessions. This fix adds null checks to prevent crashes when
validating expired tokens.

Generate only the commit message:
```

### Advanced Prompt Features
- **Multi-step reasoning**: First understand context, then generate message
- **Pattern detection**: Recognize bug fixes, features, refactors from history
- **Relationship analysis**: Understand which files changed together and why
- **Breaking change detection**: Identify and flag breaking changes
- **Context summarization**: Condense relevant history into prompt efficiently

## 13. Error Handling & Edge Cases

### Scenarios
1. **No changes detected**: Clear message, exit gracefully
2. **Model not found**: Prompt to download, provide instructions
3. **Large diff**: Chunk or summarize intelligently
4. **Binary files**: Skip or note in message
5. **Merge commits**: Special handling
6. **Empty repository**: Handle gracefully
7. **Network issues** (model download): Retry with progress

## 14. Testing Strategy

### Unit Tests
- Git diff parsing
- Message formatting
- Prompt generation
- Config management

### Integration Tests
- End-to-end with sample repos
- Model inference testing
- CLI argument parsing

### Manual Testing
- Real git repositories
- Various change types
- Different commit conventions

## 15. Performance Targets

- **Model Loading**: <2 seconds (cached)
- **Inference**: <5 seconds for typical diff
- **Total Time**: <10 seconds end-to-end
- **Memory**: <2GB RAM usage
- **Disk**: <5GB total (model + tool)

## 16. Security & Privacy

- ✅ All processing local (no API calls)
- ✅ No telemetry by default (opt-in)
- ✅ No git credentials required
- ✅ Model verification (checksums)
- ✅ Sandboxed execution

## 17. Future Roadmap

### v1.0 (MVP)
- Basic git diff analysis
- Single model support
- CLI interface
- Conventional Commits format

### v1.1
- Multiple model options
- Custom templates
- Git hook integration

### v2.0
- Interactive mode
- Learning from edits
- Team model fine-tuning
- Web UI (optional)

## 18. Differentiation Strategy - Winning Users

### Primary Value Propositions

1. **"Why" Not "What"** ⭐ **MAIN DIFFERENTIATOR**
   - **Problem**: All existing tools only describe what changed
   - **Solution**: CommitMe analyzes git history to understand WHY
   - **Marketing**: "The only AI commit tool that explains WHY, not just WHAT"
   - **Proof**: Reddit users explicitly complain about this gap

2. **100% Local & Private**
   - **Problem**: aicommits and others require API keys, send code to cloud
   - **Solution**: Everything runs locally, zero external dependencies
   - **Marketing**: "Your code never leaves your machine"
   - **Target**: Privacy-conscious developers, enterprise users

3. **Zero Cost Forever**
   - **Problem**: API-based solutions cost money per commit
   - **Solution**: One-time model download, unlimited usage
   - **Marketing**: "Free forever, no API limits, no hidden costs"
   - **Target**: Individual developers, small teams

4. **Context-Aware Intelligence**
   - **Problem**: Other tools only see current diff
   - **Solution**: Analyzes git history, patterns, relationships
   - **Marketing**: "Understands your project's context and patterns"
   - **Target**: Teams with complex codebases

### Marketing Messages

**Tagline Options:**
- "Understand the 'why', not just the 'what'"
- "Local AI that actually understands your code"
- "Commit messages with context, not just code"
- "The only commit tool that explains WHY"

**Key Messaging:**
- "Stop wasting 10 minutes on commit messages"
- "No API keys, no cloud, no limits"
- "Built for developers who care about context"
- "The commit tool Reddit users actually want"

### Competitive Positioning

**vs. aicommits:**
- ✅ Local vs. Cloud
- ✅ Free vs. Paid (API costs)
- ✅ Privacy vs. Data sharing
- ✅ Context-aware vs. Diff-only
- ✅ "Why" vs. "What"

**vs. Ollama solutions:**
- ✅ Easy install vs. Manual setup
- ✅ Context-aware vs. Basic prompts
- ✅ "Why" focus vs. "What" only
- ✅ Optimized prompts vs. Generic

### User Acquisition Strategy

1. **Reddit Communities**
   - r/LocalLLaMA (address the "why" complaint directly)
   - r/programming, r/git, r/devops
   - Show how we solve their exact problem

2. **GitHub**
   - Open source the tool
   - Compare with aicommits in README
   - Showcase "why" examples

3. **Developer Communities**
   - Hacker News launch
   - Product Hunt
   - Dev.to articles

4. **Content Marketing**
   - Blog: "Why AI commit tools fail (and how we fix it)"
   - Examples: Before/after commit messages
   - Tutorial: "Understanding commit context"

## 19. Open Questions

1. **Model Selection**: Which model performs best for this task?
2. **Quantization Level**: Balance between quality and speed?
3. **Prompt Strategy**: Single-shot vs. multi-step reasoning?
4. **Distribution**: Include model in package or separate download?
5. **Convention Support**: Which conventions to support initially?

## 20. Success Criteria

- [ ] Installation takes <2 minutes
- [ ] First successful commit message in <5 minutes
- [ ] 80%+ of messages require minimal editing
- [ ] Works on CPU-only machines (no GPU required)
- [ ] Cross-platform (Windows, macOS, Linux)
- [ ] Clear documentation and examples

---

## Next Steps

1. **Model Evaluation**: Test 2-3 candidate models with sample diffs (focus on "why" understanding)
2. **Context Analysis Prototype**: Build git history analysis module
3. **Prompt Engineering**: Develop "why-aware" prompts with context
4. **MVP Prototype**: Build minimal CLI + context-aware git analysis + LLM
5. **Quality Testing**: Compare generated messages with aicommits (show "why" advantage)
6. **User Testing**: Get feedback from Reddit r/LocalLLaMA community
7. **Iterate**: Refine prompts, context extraction, and model selection
8. **Package & Launch**: Prepare for distribution on commitme.tech

