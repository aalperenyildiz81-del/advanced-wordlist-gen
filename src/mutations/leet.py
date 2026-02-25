"""Leet speak mutation strategy."""

from typing import Set
from itertools import product
from .base import MutationStrategy


class LeetMutation(MutationStrategy):
    """Generate leet speak variations."""
    
    DEFAULT_MAPPING = {
        'a': ['4', '@'],
        'e': ['3'],
        'i': ['1', '!'],
        'o': ['0'],
        's': ['5', '$'],
        't': ['7', '+'],
        'l': ['1', '|'],
        'b': ['8'],
        'g': ['6', '9'],
        'z': ['2'],
    }
    
    def __init__(self, config: dict = None):
        """Initialize leet mutation."""
        super().__init__(config)
        self.mapping = self.config.get("mapping", self.DEFAULT_MAPPING)
        self.max_replacements = self.config.get("max_replacements", 5)
    
    def mutate(self, word: str) -> Set[str]:
        """Generate leet variations of word."""
        if not self.is_enabled():
            return {word}
        
        mutations = {word}
        char_options = []
        replacement_count = 0
        
        for char in word:
            char_lower = char.lower()
            if char_lower in self.mapping and replacement_count < self.max_replacements:
                options = [char] + self.mapping[char_lower]
                char_options.append(options)
                replacement_count += 1
            else:
                char_options.append([char])
        
        # Generate all combinations
        for combination in product(*char_options):
            mutations.add(''.join(combination))
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
