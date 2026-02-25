"""GPT-based word generator."""

import openai
import logging
import re
from typing import Set, Optional
from .base import BaseGenerator


logger = logging.getLogger(__name__)


class GPTGenerator(BaseGenerator):
    """Generate words using OpenAI GPT."""
    
    def __init__(self, api_key: str, config: dict = None):
        """Initialize GPT generator.
        
        Args:
            api_key: OpenAI API key
            config: Configuration dictionary
        """
        super().__init__(config)
        self.api_key = api_key
        openai.api_key = api_key
        self.model = self.config.get("model", "gpt-3.5-turbo")
        self.temperature = self.config.get("temperature", 0.7)
        self.max_tokens = self.config.get("max_tokens", 2000)
    
    def generate(self, words: list = None, industry: Optional[str] = None) -> Set[str]:
        """Generate related words using GPT.
        
        Args:
            words: Input words
            industry: Target industry context
            
        Returns:
            Set of generated words
        """
        if not self.is_enabled() or not words:
            return set()
        
        generated = set()
        
        for word in words:
            try:
                prompt = self._build_prompt(word, industry)
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a creative wordlist generator"},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=self.temperature,
                    max_tokens=self.max_tokens,
                    timeout=30
                )
                
                content = response['choices'][0]['message']['content']
                words_extracted = self._extract_words(content)
                generated.update(words_extracted)
                logger.info(f"Generated {len(words_extracted)} words for '{word}'")
                
            except Exception as e:
                logger.error(f"Error generating words: {e}")
        
        return generated
    
    def _build_prompt(self, word: str, industry: Optional[str] = None) -> str:
        """Build GPT prompt."""
        industry_context = f"in the {industry} industry" if industry else ""
        
        return f"""Generate 30 creative and realistic variations related to '{word}' {industry_context}.
        Include:
        - Similar words
        - Related concepts
        - Common combinations
        - Industry-specific terms
        
        Output ONLY the words, one per line. No explanations."""
    
    def _extract_words(self, text: str) -> Set[str]:
        """Extract words from GPT response."""
        words = set()
        for line in text.split('\n'):
            # Clean line
            word = re.sub(r'^[\d\.\-\*\s]+', '', line).strip()
            word = re.sub(r'[^a-zA-Z0-9_\-]', '', word)
            
            if 3 <= len(word) <= 50:
                words.add(word.lower())
        
        return words
