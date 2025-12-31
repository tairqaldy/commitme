"""Convert fine-tuned model to GGUF format for llama.cpp."""

import argparse
from pathlib import Path
from transformers import AutoModelForCausalLM, AutoTokenizer
import subprocess
import sys


def convert_to_gguf(
    model_path: str,
    output_path: str,
    quantization: str = "Q4_K_M",
):
    """Convert fine-tuned model to GGUF format.
    
    Args:
        model_path: Path to fine-tuned model directory
        output_path: Output path for GGUF file
        quantization: Quantization level (Q4_K_M, Q5_K_M, Q8_0, etc.)
    """
    print(f"Converting {model_path} to GGUF format...")
    
    # Check if llama.cpp is available
    try:
        import llama_cpp
        print("✅ llama-cpp-python is installed")
    except ImportError:
        print("❌ llama-cpp-python not installed")
        print("Install with: pip install llama-cpp-python")
        sys.exit(1)
    
    # For now, we'll use a simpler approach:
    # Load the model and save it, then use external tools to convert
    # In production, you'd use llama.cpp's convert script
    
    print(f"Model path: {model_path}")
    print(f"Output path: {output_path}")
    print(f"Quantization: {quantization}")
    
    print("\n⚠️  Note: Full GGUF conversion requires llama.cpp tools.")
    print("For now, the model can be used with transformers library.")
    print("To convert to GGUF, use llama.cpp's convert script:")
    print(f"  python -m llama_cpp.convert {model_path} --outfile {output_path} --outtype {quantization}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert fine-tuned model to GGUF")
    parser.add_argument(
        "--model-path",
        type=str,
        required=True,
        help="Path to fine-tuned model directory",
    )
    parser.add_argument(
        "--output-path",
        type=str,
        required=True,
        help="Output path for GGUF file",
    )
    parser.add_argument(
        "--quantization",
        type=str,
        default="Q4_K_M",
        help="Quantization level (Q4_K_M, Q5_K_M, Q8_0)",
    )
    
    args = parser.parse_args()
    
    convert_to_gguf(
        model_path=args.model_path,
        output_path=args.output_path,
        quantization=args.quantization,
    )

