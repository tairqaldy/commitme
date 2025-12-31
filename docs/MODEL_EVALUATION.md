# LLM Model Evaluation for Commit Message Generation

## Evaluation Criteria

| Criterion | Weight | Description |
|-----------|--------|-------------|
| **Speed** | 30% | Inference time <5s on CPU |
| **Quality** | 40% | Message clarity, convention adherence |
| **Size** | 15% | Download size <4GB, RAM usage <2GB |
| **License** | 10% | Permissive (MIT/Apache preferred) |
| **Ease of Use** | 5% | Integration simplicity |

## Candidate Models

### 1. Llama 3.2 1B Instruct (Q4_K_M)
- **Provider**: Meta
- **Size**: ~1.2GB (quantized)
- **Format**: GGUF
- **License**: Meta Custom License (commercial use allowed)
- **Pros**:
  - Excellent instruction following
  - Fast inference
  - Good balance of size/quality
- **Cons**:
  - License requires attribution
  - May need fine-tuning for commit messages
- **Inference Engine**: llama.cpp
- **Download**: Hugging Face (TheBloke/Llama-3.2-1B-Instruct-GGUF)

### 2. Phi-3 Mini (1.3B/3.8B)
- **Provider**: Microsoft
- **Size**: ~1-2GB (quantized)
- **Format**: GGUF or ONNX
- **License**: MIT
- **Pros**:
  - Excellent for code understanding
  - MIT license (very permissive)
  - Good performance
- **Cons**:
  - Slightly larger than 1B models
- **Inference Engine**: llama.cpp or ONNX Runtime
- **Download**: Hugging Face (microsoft/Phi-3-mini-4k-instruct)

### 3. Qwen2.5 0.5B/1.5B
- **Provider**: Alibaba
- **Size**: ~0.5-1GB (quantized)
- **Format**: GGUF
- **License**: Apache 2.0
- **Pros**:
  - Extremely fast
  - Very small size
  - Apache 2.0 license
- **Cons**:
  - May have lower quality for complex changes
  - Less tested for this use case
- **Inference Engine**: llama.cpp
- **Download**: Hugging Face (Qwen/Qwen2.5-0.5B-Instruct)

### 4. Gemma 2B
- **Provider**: Google
- **Size**: ~1.5GB (quantized)
- **Format**: GGUF
- **License**: Gemma Terms (permissive)
- **Pros**:
  - Good instruction following
  - Google-backed
- **Cons**:
  - License terms to review
- **Inference Engine**: llama.cpp
- **Download**: Hugging Face (google/gemma-2b-it)

### 5. TinyLlama 1.1B
- **Provider**: Community
- **Size**: ~0.7GB (quantized)
- **Format**: GGUF
- **License**: Apache 2.0
- **Pros**:
  - Very fast
  - Small size
  - Apache 2.0
- **Cons**:
  - May need fine-tuning
  - Older architecture
- **Inference Engine**: llama.cpp
- **Download**: Hugging Face (TinyLlama/TinyLlama-1.1B-Chat-v1.0)

## Recommended Testing Approach

### Test Dataset
Create 10-15 sample git diffs covering:
- Simple bug fixes
- Feature additions
- Refactoring
- Documentation changes
- Multi-file changes
- Breaking changes

### Evaluation Metrics
1. **Speed**: Average inference time (target <5s)
2. **Quality Score**: Manual review (1-5 scale)
   - Clarity
   - Convention adherence
   - Accuracy
   - Completeness
   - **"Why" Explanation Quality** ⭐ (KEY METRIC)
3. **Edit Distance**: How much user needs to edit
4. **Acceptance Rate**: % of messages used as-is
5. **Context Understanding**: How well model uses git history to infer "why"

### Test Script
```python
# Example test structure
test_cases = [
    {
        "diff": "...",
        "expected_type": "fix",
        "expected_scope": "auth",
        "complexity": "simple"
    },
    # ... more test cases
]
```

## Recommendation Priority

### Phase 1: Quick Test (Top 3)
1. **Phi-3 Mini 1.3B** - Best license, good code understanding
2. **Llama 3.2 1B** - Excellent instruction following
3. **Qwen2.5 1.5B** - Fastest, good license

### Phase 2: Fine-tuning (if needed)
- If quality is insufficient, consider fine-tuning on commit message dataset
- Use Hugging Face datasets of commit messages
- Fine-tune with LoRA for efficiency

## Implementation Notes

### Model Loading Strategy
```python
# Pseudo-code
class ModelManager:
    def __init__(self):
        self.model_cache = Path.home() / ".commitme" / "models"
        self.default_model = "phi-3-mini-1.3b-q4_k_m"
    
    def ensure_model(self):
        if not self.model_exists():
            self.download_model()
    
    def load_model(self):
        # Use llama-cpp-python
        from llama_cpp import Llama
        return Llama(model_path=self.model_path)
```

### Quantization Levels
- **Q4_K_M**: Good balance (recommended)
- **Q5_K_M**: Better quality, slightly slower
- **Q8_0**: Best quality, larger size
- **Q2_K**: Fastest, lower quality

## Decision Matrix

| Model | Speed | Quality | Size | License | Total Score |
|-------|-------|---------|------|---------|-------------|
| Phi-3 Mini 1.3B | 9 | 9 | 8 | 10 | **9.0** |
| Llama 3.2 1B | 9 | 9 | 9 | 7 | **8.8** |
| Qwen2.5 1.5B | 10 | 7 | 10 | 10 | **8.5** |
| Gemma 2B | 8 | 8 | 8 | 8 | **8.0** |
| TinyLlama 1.1B | 10 | 6 | 10 | 10 | **7.8** |

**Initial Recommendation**: Start with **Phi-3 Mini 1.3B** or **Llama 3.2 1B**, test both, then decide.

