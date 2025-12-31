# CommitMe Setup Guide

## Quick Start

### 1. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# For development
pip install -r requirements-dev.txt
```

### 2. Prepare Fine-Tuning Data

The fine-tuning script will download and process the commitpackmeta dataset:

```bash
python scripts/prepare_finetuning_data.py \
    --dataset bigcode/commitpackmeta \
    --output-dir data/finetuning \
    --max-samples 100000 \
    --train-split 0.9
```

This will:
- Download the commitpackmeta dataset (76.7M commits)
- Process up to 100,000 samples
- Format them for training
- Split into train/validation sets
- Save to `data/finetuning/train.jsonl` and `data/finetuning/val.jsonl`

**Note**: Processing 100k samples may take 10-30 minutes depending on your connection.

### 3. Fine-Tune Phi-3 Mini

```bash
python scripts/finetune_phi3.py \
    --model-name microsoft/Phi-3-mini-4k-instruct \
    --train-file data/finetuning/train.jsonl \
    --val-file data/finetuning/val.jsonl \
    --output-dir models/phi3-commitme \
    --batch-size 4 \
    --learning-rate 2e-4 \
    --num-epochs 3
```

**Requirements**:
- GPU recommended (CUDA) for faster training
- ~8GB GPU memory for batch_size=4
- CPU training is possible but much slower

**Training Time**:
- GPU: ~2-4 hours for 100k samples, 3 epochs
- CPU: ~12-24 hours (not recommended)

### 4. Convert to GGUF (Optional)

For use with llama.cpp (faster inference):

```bash
# This requires llama.cpp tools
# For now, the model works with transformers library
python scripts/convert_to_gguf.py \
    --model-path models/phi3-commitme \
    --output-path models/phi3-commitme.gguf \
    --quantization Q4_K_M
```

### 5. Install Package

```bash
pip install -e .
```

### 6. Test It!

```bash
# Make some changes
git add .
commitme generate --preview
```

## Configuration

Configuration is stored in `~/.commitme/config.toml` (created on first run).

Default settings:
- Model: `microsoft/Phi-3-mini-4k-instruct`
- Context depth: 3 commits
- Convention: Conventional Commits
- Temperature: 0.7

## Troubleshooting

### Model Not Found

If you get "Model not found" error:
1. Check that fine-tuning completed successfully
2. Verify model is in `models/phi3-commitme/`
3. Or set custom model path: `commitme generate --model /path/to/model`

### Out of Memory

If you run out of memory during fine-tuning:
- Reduce `--batch-size` (try 2 or 1)
- Reduce `--max-samples` (try 50000)
- Use gradient checkpointing (add to training script)

### Slow Inference

- Use GPU if available
- Convert to GGUF format for faster CPU inference
- Reduce `--context-depth` (fewer commits to analyze)

## Next Steps

1. ✅ Fine-tune the model
2. ✅ Test on your repositories
3. ✅ Adjust prompts if needed
4. ✅ Convert to GGUF for production
5. ✅ Package for distribution

## Dataset Information

The [commitpackmeta dataset](https://huggingface.co/datasets/bigcode/commitpackmeta) contains:
- 76.7M commits
- Commit messages (subject + body)
- File changes (old_file, new_file)
- Repository information

We use a subset (100k samples) for fine-tuning to balance quality and training time.

