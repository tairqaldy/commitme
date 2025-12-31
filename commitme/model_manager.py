"""Model management: download, load, and cache LLM models."""

from pathlib import Path
from typing import Optional
import subprocess
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from commitme.config import get_config

console = Console()


class ModelManager:
    """Manages LLM model lifecycle: download, cache, load."""
    
    def __init__(self, model_name: Optional[str] = None):
        """Initialize model manager.
        
        Args:
            model_name: Model name or path. If None, uses config default.
        """
        self.config = get_config()
        self.model_name = model_name or self.config.fine_tuned_model_name or self.config.model_name
        self.model_cache = self.config.model_cache_dir
        
        # Ensure cache directory exists
        self.model_cache.mkdir(parents=True, exist_ok=True)
    
    def get_model_path(self) -> Path:
        """Get path to model file.
        
        Returns:
            Path to model file (GGUF format expected)
        """
        # If it's a local path, return as-is
        if Path(self.model_name).exists():
            return Path(self.model_name)
        
        # Check if model is already cached
        model_file = self.model_cache / f"{self.model_name.replace('/', '_')}.gguf"
        if model_file.exists():
            return model_file
        
        # For Hugging Face models, we'll need to download and convert
        # For now, return the cache path where it should be
        return model_file
    
    def ensure_model(self) -> bool:
        """Ensure model is downloaded and available.
        
        Returns:
            True if model is available, False otherwise
        """
        model_path = self.get_model_path()
        
        if model_path.exists():
            console.print(f"✅ Model found: {model_path}", style="green")
            return True
        
        console.print(f"❌ Model not found: {model_path}", style="red")
        console.print("Please download the model first using the fine-tuning script.")
        return False
    
    def load_model(self):
        """Load model using llama-cpp-python.
        
        Returns:
            Llama model instance
        """
        try:
            from llama_cpp import Llama
        except ImportError:
            console.print("❌ llama-cpp-python not installed. Install with: pip install llama-cpp-python", style="red")
            raise
        
        model_path = self.get_model_path()
        
        if not model_path.exists():
            raise FileNotFoundError(
                f"Model not found: {model_path}\n"
                "Please run the fine-tuning script first to generate the model."
            )
        
        console.print(f"Loading model from {model_path}...", style="cyan")
        
        # Load model with appropriate settings
        model = Llama(
            model_path=str(model_path),
            n_ctx=2048,  # Context window
            n_threads=4,  # CPU threads
            verbose=False,
        )
        
        console.print("✅ Model loaded successfully", style="green")
        return model
    
    def download_base_model(self, model_name: str = "microsoft/Phi-3-mini-4k-instruct"):
        """Download base model from Hugging Face.
        
        Args:
            model_name: Hugging Face model name
        """
        from huggingface_hub import snapshot_download
        
        console.print(f"Downloading base model: {model_name}...", style="cyan")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("Downloading...", total=None)
            
            try:
                snapshot_download(
                    repo_id=model_name,
                    local_dir=str(self.model_cache / model_name.replace("/", "_")),
                    local_dir_use_symlinks=False,
                )
                progress.update(task, completed=True)
                console.print("✅ Model downloaded successfully", style="green")
            except Exception as e:
                console.print(f"❌ Error downloading model: {e}", style="red")
                raise

