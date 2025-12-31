# Key Decisions & Summary

## Project Identity

- **Name**: CommitMe
- **Domain**: commitme.tech
- **Tagline**: "Understand the 'why', not just the 'what'"
- **Technology**: Python (local-first, CLI tool)

## Core Differentiation Strategy

### Primary Differentiator: "Why" Not "What" ⭐

**Decision**: Focus on explaining WHY changes were made, not just WHAT changed.

**Rationale:**

- Reddit users explicitly complain about this gap
- All existing tools (aicommits, Ollama solutions) fail here
- Git history provides rich context for understanding "why"
- This is a clear, defensible competitive advantage

**Implementation:**

- Context-aware git history analysis
- "Why-aware" prompt engineering
- Multi-part commit messages (subject + body explaining reasoning)

### Secondary Differentiators

1. **100% Local & Private**

   - No API keys required
   - No data leaves machine
   - Enterprise-friendly (privacy compliance)
2. **Zero Cost Forever**

   - One-time model download
   - No per-commit API fees
   - Unlimited usage
3. **Context-Aware Intelligence**

   - Analyzes git history (last N commits)
   - Finds related commits
   - Understands project patterns
4. **Easy Installation**

   - Single command: `pip install commitme`
   - Auto-downloads model
   - Works out of the box

## Technical Decisions

### Technology Stack: Python

**Rationale:**

- Excellent git libraries (GitPython)
- Strong LLM ecosystem (llama-cpp-python)
- Easy CLI creation (typer)
- Simple distribution (pip)
- Cross-platform support

### LLM Model: Phi-3 Mini 1.3B (Primary) or Llama 3.2 1B (Alternative)

**Rationale:**

- Small size (~1-2GB quantized)
- Fast inference (<5s on CPU)
- Good code understanding (Phi-3) or instruction following (Llama)
- Permissive licenses (MIT or Meta)
- GGUF format (llama.cpp compatible)

**Decision**: Test both, choose based on "why" understanding quality

### Architecture: Context-Aware Pipeline

**Key Components:**

1. **Context Analyzer** ⭐ (NEW - key differentiator)

   - Extracts git history context
   - Finds related commits
   - Detects patterns
   - Builds "why" signals
2. **Git Analyzer**

   - Extracts current diff
   - Parses file changes
3. **Prompt Engineer**

   - "Why-aware" prompts
   - Context-enriched templates
4. **Message Generator**

   - LLM inference with context
   - Multi-part message generation
5. **Formatter**

   - Conventional Commits format
   - Validation

## Competitive Positioning

### vs. aicommits

**Our Advantages:**

- ✅ Explains "why" (they don't)
- ✅ Local processing (they're cloud)
- ✅ Zero cost (they charge per commit)
- ✅ Privacy (they send code to cloud)
- ✅ Context-aware (they only see current diff)

**Their Advantages:**

- ✅ Easier setup (but we match this)
- ✅ Larger model (but we're fast enough)
- ✅ More established (but we have better value prop)

### vs. Ollama Solutions

**Our Advantages:**

- ✅ Easy installation (they require manual setup)
- ✅ Context-aware (they don't use git history)
- ✅ "Why" focus (they're generic)
- ✅ Optimized prompts (they're basic)

**Their Advantages:**

- ✅ More model options (but we'll support multiple)
- ✅ Community-driven (but we're more focused)

## Marketing Strategy

### Target Communities

1. **r/LocalLLaMA** (Primary)

   - Address exact "why" complaint
   - Show local-first solution
   - Demonstrate context awareness
2. **r/programming, r/git**

   - Showcase local-first approach
   - Privacy and cost benefits
3. **GitHub**

   - Open source the tool
   - Compare directly with aicommits
   - Showcase "why" examples
4. **Hacker News, Product Hunt**

   - Launch announcement
   - Focus on differentiation

### Key Messages

1. **Primary**: "The only AI commit tool that explains WHY"
2. **Privacy**: "Your code never leaves your machine"
3. **Cost**: "Free forever, no API limits"
4. **Quality**: "Context-aware messages that actually help"

## Success Criteria

### Adoption

- GitHub stars: 1k+ first month
- PyPI downloads: 10k+ first quarter
- Active users: 1k+ monthly

### Quality

- User satisfaction: 80%+ prefer over aicommits
- "Why" quality: 4/5+ average rating
- Message acceptance: 80%+ require minimal editing

### Technical

- Inference time: <5s on CPU
- Model size: <2GB
- Installation: <2 minutes

## Implementation Roadmap

### Phase 1: Model Evaluation (Week 1)

- Test Phi-3 Mini 1.3B
- Test Llama 3.2 1B
- Evaluate "why" understanding quality
- Choose best model

### Phase 2: Core Implementation (Week 2-3)

- Context analyzer (git history extraction)
- "Why-aware" prompt engineering
- Git diff analysis
- LLM integration
- CLI interface

### Phase 3: Quality & Testing (Week 4)

- Compare with aicommits output
- User testing (Reddit community)
- Refine prompts and context extraction
- Performance optimization

### Phase 4: Launch (Week 5-6)

- Package for PyPI
- GitHub repository
- Documentation
- Launch on Reddit, HN, Product Hunt

## Risk Mitigation

### Risk 1: Model Quality

- **Mitigation**: Fine-tune on commit message dataset, optimize prompts

### Risk 2: Speed

- **Mitigation**: Use quantized models, optimize inference, target <5s

### Risk 3: aicommits Improves

- **Mitigation**: First-mover advantage, deeper context analysis, community

### Risk 4: User Adoption

- **Mitigation**: Emphasize privacy, cost, quality, easy installation

## Key Insights from Research

1. **The "Why" Problem is Real**: Reddit users explicitly complain about it
2. **Market Gap Exists**: No tool currently solves this
3. **Local-First is Valued**: Privacy and cost are important
4. **Easy Installation Matters**: Users want convenience
5. **Context is Key**: Git history provides rich signals

## Next Steps

1. ✅ PRD complete with differentiation strategy
2. ✅ Competitive analysis complete
3. ✅ Technical architecture defined
4. ⏳ Model evaluation (next)
5. ⏳ Prototype development
6. ⏳ User testing
7. ⏳ Launch

---

**Status**: Planning complete. Ready for implementation with clear competitive advantage! 🚀
