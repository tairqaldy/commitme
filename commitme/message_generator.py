"""Commit message generation using local LLM."""

from typing import Optional, Dict
from rich.console import Console
from commitme.model_manager import ModelManager
from commitme.prompt_engineer import PromptEngineer
from commitme.context_analyzer import ContextAnalyzer
from commitme.git_analyzer import GitAnalyzer
from commitme.config import get_config

console = Console()


class MessageGenerator:
    """Generates commit messages using local LLM with context awareness."""
    
    def __init__(self, model_name: Optional[str] = None):
        """Initialize message generator.
        
        Args:
            model_name: Optional model name override
        """
        self.config = get_config()
        self.model_manager = ModelManager(model_name=model_name)
        self.prompt_engineer = PromptEngineer()
        self.model = None  # Lazy load
    
    def _ensure_model_loaded(self):
        """Ensure model is loaded (lazy loading)."""
        if self.model is None:
            if not self.model_manager.ensure_model():
                raise RuntimeError("Model not available. Please run fine-tuning first.")
            self.model = self.model_manager.load_model()
    
    def generate(
        self,
        diff: str,
        context: Optional[str] = None,
        context_depth: int = 3,
        git_analyzer: Optional[GitAnalyzer] = None,
    ) -> str:
        """Generate commit message from diff with context.
        
        Args:
            diff: Git diff text
            context: Optional pre-built context string
            context_depth: Number of commits to analyze for context
            git_analyzer: Optional GitAnalyzer instance for context extraction
        
        Returns:
            Generated commit message
        """
        self._ensure_model_loaded()
        
        # Build context if not provided and git_analyzer is available
        if context is None and git_analyzer is not None:
            context_analyzer = ContextAnalyzer(git_analyzer)
            context = context_analyzer.build_context_prompt(
                diff,
                context_depth=context_depth,
                include_related=True,
            )
        
        # Build prompt
        prompt = self.prompt_engineer.build_why_aware_prompt(
            diff=diff,
            context=context,
            convention=self.config.convention,
        )
        
        # Format for Phi-3
        formatted_prompt = self.prompt_engineer.format_for_phi3(prompt)
        
        # Generate
        console.print("Generating commit message...", style="cyan")
        
        response = self.model(
            formatted_prompt,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            stop=["<|end|>", "<|user|>"],
            echo=False,
        )
        
        # Extract message from response
        if isinstance(response, dict):
            text = response.get("choices", [{}])[0].get("text", "")
        else:
            text = str(response)
        
        message = self.prompt_engineer.extract_message(text)
        
        return message

