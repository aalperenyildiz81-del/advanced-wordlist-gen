"""Combination mutation strategy."""

from typing import Set, List
from .base import MutationStrategy


class CombinationMutation(MutationStrategy):
    """Combine multiple words and variations."""
    
    def __init__(self, config: dict = None):
        """Initialize combination mutation."""
        super().__init__(config)
        self.separators = self.config.get("separators", ["", "-", "_", ".", ""])
        self.max_combinations = self.config.get("max_combinations", 100)
    
    def mutate(self, word: str) -> Set[str]:
        """Generate combination variations (word + suffix/prefix)."""
        if not self.is_enabled():
            return {word}
        
        mutations = {word}
        
        # Common suffixes
        suffixes = [
            "123", "2024", "2025", "!@#", "admin", "user", "test",
            "dev", "prod", "staging", "api", "portal", "login"
        ]
        
        # Common prefixes
        prefixes = [
            "admin", "super", "root", "test", "dev", "new", "old", "prod"
        ]
        
        # Combine with suffixes
        for suffix in suffixes:
            for sep in self.separators:
                mutations.add(f"{word}{sep}{suffix}")
        
        # Combine with prefixes
        for prefix in prefixes:
            for sep in self.separators:
                mutations.add(f"{prefix}{sep}{word}")
        
        # Year combinations
        for year in range(2020, 2030):
            for sep in self.separators:
                mutations.add(f"{word}{sep}{year}")
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
