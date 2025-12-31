"""Prompt engineering for "why-aware" commit message generation."""

from typing import Dict, Optional
from commitme.config import get_config


class PromptEngineer:
    """Creates prompts optimized for understanding WHY changes were made."""
    
    def __init__(self):
        """Initialize prompt engineer."""
        self.config = get_config()
    
    def build_why_aware_prompt(
        self,
        diff: str,
        context: Optional[str] = None,
        convention: str = "conventional",
    ) -> str:
        """Build "why-aware" prompt for commit message generation.
        
        Args:
            diff: Git diff text
            context: Additional context from git history
            convention: Commit message convention (conventional, simple, custom)
        
        Returns:
            Complete prompt for LLM
        """
        base_prompt = self._get_base_prompt(convention)
        
        # Add context if provided
        if context:
            prompt = f"""{base_prompt}

{context}

Analyze the context and current changes to understand WHY the changes were made, then generate a commit message:"""
        else:
            prompt = f"""{base_prompt}

<current_changes>
{diff}
</current_changes>

Analyze the changes and generate a commit message:"""
        
        return prompt
    
    def _get_base_prompt(self, convention: str) -> str:
        """Get base prompt template based on convention.
        
        Args:
            convention: Commit message convention
        
        Returns:
            Base prompt template
        """
        if convention == "conventional":
            return """You are an expert at writing git commit messages following the Conventional Commits specification.

Your task is to understand WHY the changes were made, not just WHAT changed. A good commit message explains the reasoning and context behind the changes.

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
6. Use any provided context to infer the "why"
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

Generate only the commit message:"""
        
        elif convention == "simple":
            return """You are an expert at writing git commit messages.

Your task is to understand WHY the changes were made, not just WHAT changed.

Generate a clear, concise commit message that explains:
1. What changed
2. Why it was changed

Keep the message under 72 characters if possible, but include a body explaining the "why" if needed.

Generate only the commit message:"""
        
        else:  # custom
            return """You are an expert at writing git commit messages.

Your task is to understand WHY the changes were made, not just WHAT changed.

Generate a commit message that explains the reasoning behind the changes.

Generate only the commit message:"""
    
    def format_for_phi3(self, prompt: str) -> str:
        """Format prompt for Phi-3 chat template.
        
        Args:
            prompt: Raw prompt text
        
        Returns:
            Formatted prompt for Phi-3
        """
        # Phi-3 uses: <|user|>\n{prompt}<|end|>\n<|assistant|>\n
        return f"<|user|>\n{prompt}<|end|>\n<|assistant|>\n"
    
    def extract_message(self, response: str) -> str:
        """Extract commit message from LLM response.
        
        Args:
            response: Raw LLM response
        
        Returns:
            Cleaned commit message
        """
        # Remove Phi-3 formatting if present
        response = response.replace("<|end|>", "").strip()
        response = response.replace("<|assistant|>", "").strip()
        response = response.replace("<|user|>", "").strip()
        
        # Extract message (everything before any explanation or metadata)
        lines = response.split("\n")
        message_lines = []
        
        for line in lines:
            line = line.strip()
            # Stop at common explanation prefixes
            if line.lower().startswith(("here's", "here is", "the commit", "this is")):
                break
            if line and not line.startswith("#"):
                message_lines.append(line)
        
        message = "\n".join(message_lines).strip()
        
        # Ensure it's not empty
        if not message:
            return response.strip()
        
        return message

