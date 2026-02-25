"""Special character mutation strategy."""

from typing import Set
from itertools import product
from .base import MutationStrategy


class SpecialCharMutation(MutationStrategy):
    """Generate variations with special characters."""
    
    DEFAULT_SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def __init__(self, config: dict = None):
        """Initialize special character mutation."""
        super().__init__(config)
        self.special_chars = self.config.get("special_chars", self.DEFAULT_SPECIAL_CHARS)
        self.positions = self.config.get("positions", ["left", "right"])
        self.max_chars = self.config.get("max_chars", 2)
    
    def mutate(self, word: str) -> Set[str]:
        """Generate variations with special characters."""
        if not self.is_enabled():
            return {word}
        
        mutations = {word}
        
        # Add special chars at different positions
        for char in self.special_chars[:min(5, len(self.special_chars))]:
            if "left" in self.positions:
                mutations.add(f"{char}{word}")
            
            if "right" in self.positions:
                mutations.add(f"{word}{char}")
            
            if "both" in self.positions:
                mutations.add(f"{char}{word}{char}")
        
        # Multiple special characters
        if self.max_chars > 1:
            for combo in product(self.special_chars[:3], repeat=min(2, self.max_chars)):
                combo_str = ''.join(combo)
                if "left" in self.positions:
                    mutations.add(f"{combo_str}{word}")
                if "right" in self.positions:
                    mutations.add(f"{word}{combo_str}")
        
        # Numbers mixed with word
        for num in range(10):
            if "left" in self.positions:
                mutations.add(f"{num}{word}")
            if "right" in self.positions:
                mutations.add(f"{word}{num}")
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
