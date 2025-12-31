"""Configuration management for CommitMe."""

from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class CommitMeConfig(BaseSettings):
    """CommitMe configuration settings."""
    
    model_config = SettingsConfigDict(
        env_prefix="COMMITME_",
        case_sensitive=False,
    )
    
    # Model settings
    model_name: str = "microsoft/Phi-3-mini-4k-instruct"
    model_cache_dir: Path = Path.home() / ".commitme" / "models"
    fine_tuned_model_name: Optional[str] = None
    
    # Generation settings
    convention: str = "conventional"  # conventional, simple, custom
    max_length: int = 72
    include_scope: bool = True
    temperature: float = 0.7
    max_tokens: int = 150
    
    # Git settings
    auto_stage: bool = False
    default_range: str = "staged"  # staged, unstaged, all, time_range
    context_depth: int = 3  # Number of previous commits to analyze for "why"
    
    # Fine-tuning settings
    dataset_name: str = "bigcode/commitpackmeta"
    fine_tune_output_dir: Path = Path.home() / ".commitme" / "fine_tuned"
    batch_size: int = 4
    learning_rate: float = 2e-4
    num_epochs: int = 3
    max_seq_length: int = 512
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Ensure directories exist
        self.model_cache_dir.mkdir(parents=True, exist_ok=True)
        self.fine_tune_output_dir.mkdir(parents=True, exist_ok=True)


def get_config() -> CommitMeConfig:
    """Get CommitMe configuration."""
    config_path = Path.home() / ".commitme" / "config.toml"
    
    if config_path.exists():
        import tomli
        with open(config_path, "rb") as f:
            config_dict = tomli.load(f)
        return CommitMeConfig(**config_dict)
    
    return CommitMeConfig()

