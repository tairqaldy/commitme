"""Prepare commitpackmeta dataset for fine-tuning Phi-3 Mini."""

import json
from pathlib import Path
from datasets import load_dataset
from tqdm import tqdm
from typing import Dict, List


def format_commit_for_training(example: Dict) -> Dict:
    """Format a commit example for training.
    
    Creates a prompt-response pair where:
    - Prompt: Git diff + context
    - Response: Commit message explaining WHY
    """
    # Extract commit information
    commit_hash = example.get("commit", "")
    subject = example.get("subject", "").strip()
    message = example.get("message", "").strip()
    old_file = example.get("old_file", "")
    new_file = example.get("new_file", "")
    
    # Build diff representation
    diff_parts = []
    if old_file and old_file != ":":
        diff_parts.append(f"--- {old_file}")
    if new_file and new_file != ":":
        diff_parts.append(f"+++ {new_file}")
    
    # Use the message as the target (it should explain why)
    # If message is same as subject, use subject only
    if message == subject or not message:
        target_message = subject
    else:
        target_message = f"{subject}\n\n{message}"
    
    # Build training prompt
    # Format: "Analyze this git diff and explain WHY the changes were made:\n\n<diff>\n\nGenerate a commit message:"
    prompt = f"""Analyze this git diff and explain WHY the changes were made:

<diff>
{chr(10).join(diff_parts) if diff_parts else "No file changes"}
</diff>

Generate a commit message following Conventional Commits format that explains WHY:"""
    
    return {
        "prompt": prompt,
        "response": target_message,
        "commit_hash": commit_hash,
    }


def prepare_dataset(
    dataset_name: str = "bigcode/commitpackmeta",
    output_dir: Path = Path("data/finetuning"),
    max_samples: int = 100000,
    train_split: float = 0.9,
):
    """Prepare commitpackmeta dataset for fine-tuning.
    
    Args:
        dataset_name: Hugging Face dataset name
        output_dir: Directory to save processed data
        max_samples: Maximum number of samples to process
        train_split: Fraction of data for training
    """
    print(f"Loading dataset: {dataset_name}")
    dataset = load_dataset(dataset_name, split="train", streaming=False)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process samples
    train_data = []
    val_data = []
    
    print(f"Processing up to {max_samples} samples...")
    for i, example in enumerate(tqdm(dataset, total=min(max_samples, len(dataset)))):
        if i >= max_samples:
            break
        
        # Filter out invalid examples
        if not example.get("subject") or not example.get("message"):
            continue
        
        # Format for training
        formatted = format_commit_for_training(example)
        
        # Skip if response is too short or too long
        if len(formatted["response"]) < 10 or len(formatted["response"]) > 500:
            continue
        
        # Split into train/val
        if i < int(max_samples * train_split):
            train_data.append(formatted)
        else:
            val_data.append(formatted)
    
    # Save training data
    train_file = output_dir / "train.jsonl"
    print(f"Saving {len(train_data)} training samples to {train_file}")
    with open(train_file, "w", encoding="utf-8") as f:
        for item in train_data:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    
    # Save validation data
    val_file = output_dir / "val.jsonl"
    print(f"Saving {len(val_data)} validation samples to {val_file}")
    with open(val_file, "w", encoding="utf-8") as f:
        for item in val_data:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    
    print(f"\n✅ Dataset preparation complete!")
    print(f"   Training samples: {len(train_data)}")
    print(f"   Validation samples: {len(val_data)}")
    print(f"   Output directory: {output_dir}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Prepare commitpackmeta dataset for fine-tuning")
    parser.add_argument(
        "--dataset",
        type=str,
        default="bigcode/commitpackmeta",
        help="Hugging Face dataset name",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="data/finetuning",
        help="Output directory for processed data",
    )
    parser.add_argument(
        "--max-samples",
        type=int,
        default=100000,
        help="Maximum number of samples to process",
    )
    parser.add_argument(
        "--train-split",
        type=float,
        default=0.9,
        help="Fraction of data for training",
    )
    
    args = parser.parse_args()
    
    prepare_dataset(
        dataset_name=args.dataset,
        output_dir=Path(args.output_dir),
        max_samples=args.max_samples,
        train_split=args.train_split,
    )

