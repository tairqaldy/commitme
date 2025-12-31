"""Fine-tune Phi-3 Mini 1.3B on commitpackmeta dataset."""

import json
from pathlib import Path
from typing import Dict, List
import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig, get_peft_model, TaskType
from datasets import Dataset
from tqdm import tqdm


def load_training_data(data_file: Path) -> List[Dict]:
    """Load training data from JSONL file."""
    data = []
    with open(data_file, "r", encoding="utf-8") as f:
        for line in f:
            data.append(json.loads(line.strip()))
    return data


def format_prompt_response(example: Dict, tokenizer) -> Dict:
    """Format prompt and response for training.
    
    Uses Phi-3 chat template format.
    """
    prompt = example["prompt"]
    response = example["response"]
    
    # Phi-3 uses a specific chat template
    # Format: <|user|>\n{prompt}<|end|>\n<|assistant|>\n{response}<|end|>\n
    full_text = f"<|user|>\n{prompt}<|end|>\n<|assistant|>\n{response}<|end|>\n"
    
    # Tokenize
    encoded = tokenizer(
        full_text,
        truncation=True,
        max_length=512,
        padding=False,
        return_tensors=None,
    )
    
    # For causal LM, labels are the same as input_ids
    encoded["labels"] = encoded["input_ids"].copy()
    
    return encoded


def prepare_dataset_for_training(
    train_file: Path,
    val_file: Path,
    tokenizer,
    max_train_samples: int = None,
    max_val_samples: int = None,
):
    """Prepare dataset for training."""
    print("Loading training data...")
    train_data = load_training_data(train_file)
    if max_train_samples:
        train_data = train_data[:max_train_samples]
    
    print("Loading validation data...")
    val_data = load_training_data(val_file)
    if max_val_samples:
        val_data = val_data[:max_val_samples]
    
    print(f"Processing {len(train_data)} training samples...")
    train_dataset = []
    for example in tqdm(train_data):
        try:
            formatted = format_prompt_response(example, tokenizer)
            train_dataset.append(formatted)
        except Exception as e:
            print(f"Error processing example: {e}")
            continue
    
    print(f"Processing {len(val_data)} validation samples...")
    val_dataset = []
    for example in tqdm(val_data):
        try:
            formatted = format_prompt_response(example, tokenizer)
            val_dataset.append(formatted)
        except Exception as e:
            print(f"Error processing example: {e}")
            continue
    
    return Dataset.from_list(train_dataset), Dataset.from_list(val_dataset)


def main():
    """Main fine-tuning function."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Fine-tune Phi-3 Mini on commit messages")
    parser.add_argument(
        "--model-name",
        type=str,
        default="microsoft/Phi-3-mini-4k-instruct",
        help="Base model name",
    )
    parser.add_argument(
        "--train-file",
        type=str,
        default="data/finetuning/train.jsonl",
        help="Training data file",
    )
    parser.add_argument(
        "--val-file",
        type=str,
        default="data/finetuning/val.jsonl",
        help="Validation data file",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="models/phi3-commitme",
        help="Output directory for fine-tuned model",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=4,
        help="Training batch size",
    )
    parser.add_argument(
        "--learning-rate",
        type=float,
        default=2e-4,
        help="Learning rate",
    )
    parser.add_argument(
        "--num-epochs",
        type=int,
        default=3,
        help="Number of training epochs",
    )
    parser.add_argument(
        "--max-train-samples",
        type=int,
        default=None,
        help="Maximum training samples (for testing)",
    )
    parser.add_argument(
        "--max-val-samples",
        type=int,
        default=None,
        help="Maximum validation samples (for testing)",
    )
    
    args = parser.parse_args()
    
    # Check for GPU
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    # Load tokenizer and model
    print(f"Loading model: {args.model_name}")
    tokenizer = AutoTokenizer.from_pretrained(args.model_name, trust_remote_code=True)
    
    # Add padding token if not present
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name,
        trust_remote_code=True,
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        device_map="auto" if device == "cuda" else None,
    )
    
    # Configure LoRA for efficient fine-tuning
    lora_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        r=16,  # LoRA rank
        lora_alpha=32,  # LoRA alpha
        lora_dropout=0.1,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        bias="none",
    )
    
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()
    
    # Prepare dataset
    train_dataset, val_dataset = prepare_dataset_for_training(
        Path(args.train_file),
        Path(args.val_file),
        tokenizer,
        max_train_samples=args.max_train_samples,
        max_val_samples=args.max_val_samples,
    )
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=args.output_dir,
        overwrite_output_dir=True,
        num_train_epochs=args.num_epochs,
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.batch_size,
        learning_rate=args.learning_rate,
        fp16=device == "cuda",
        logging_steps=10,
        eval_steps=500,
        save_steps=500,
        evaluation_strategy="steps",
        save_total_limit=3,
        load_best_model_at_end=True,
        report_to="none",  # Disable wandb/tensorboard
    )
    
    # Data collator
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False,  # Causal LM, not masked LM
    )
    
    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        data_collator=data_collator,
    )
    
    # Train
    print("Starting training...")
    trainer.train()
    
    # Save final model
    print(f"Saving model to {args.output_dir}")
    trainer.save_model()
    tokenizer.save_pretrained(args.output_dir)
    
    print("✅ Fine-tuning complete!")


if __name__ == "__main__":
    main()

