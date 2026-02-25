"""Case variation mutation strategy."""

from typing import Set
from itertools import combinations
from .base import MutationStrategy


class CaseMutation(MutationStrategy):
    """Generate case variation mutations."""
    
    def __init__(self, config: dict = None):
        """Initialize case mutation."""
        super().__init__(config)
        self.max_variations = self.config.get("max_variations", 5)
    
    def mutate(self, word: str) -> Set[str]:
        """Generate case variations of word."""
        if not self.is_enabled():
            return {word}
        
        mutations = set()
        
        # Add common case variations
        mutations.add(word.lower())
        mutations.add(word.upper())
        mutations.add(word.capitalize())
        
        # Add camelCase variations
        if len(word) > 1:
            mutations.add(word[0].lower() + word[1:])
            mutations.add(word[0].upper() + word[1:].lower())
        
        # Add random case variations
        alpha_indices = [i for i, c in enumerate(word) if c.isalpha()]
        
        if len(alpha_indices) <= 10:
            # For short words, generate all combinations
            for r in range(1, min(len(alpha_indices) + 1, self.max_variations + 1)):
                for indices in combinations(alpha_indices, r):
                    variation = list(word)
                    for i in indices:
                        variation[i] = variation[i].upper()
                    mutations.add(''.join(variation))
        else:
            # For long words, sample combinations
            import random
            for _ in range(self.max_variations):
                variation = list(word)
                for i in random.sample(alpha_indices, random.randint(1, min(3, len(alpha_indices)))):
                    variation[i] = variation[i].upper()
                mutations.add(''.join(variation))
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
