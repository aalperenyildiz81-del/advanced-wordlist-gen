"""Phonetic variation mutation strategy."""

from typing import Set
from .base import MutationStrategy


class PhoneticMutation(MutationStrategy):
    """Generate phonetic variations based on sound-alike words."""
    
    # Phonetic substitutions
    PHONETIC_MAP = {
        'c': ['k', 's'],
        'k': ['c', 'q'],
        'f': ['ph', 'v'],
        'v': ['f', 'ph'],
        'j': ['dj', 'g'],
        'g': ['j', 'gh'],
        'q': ['k', 'qu'],
        's': ['z', 'c', 'ss'],
        'z': ['s', 'x'],
        'x': ['ex', 'z'],
        'ph': ['f', 'v'],
        'th': ['th', 'd'],
    }
    
    def __init__(self, config: dict = None):
        """Initialize phonetic mutation."""
        super().__init__(config)
        self.aggressive = self.config.get("aggressive", False)
    
    def mutate(self, word: str) -> Set[str]:
        """Generate phonetic variations."""
        if not self.is_enabled():
            return {word}
        
        mutations = {word}
        
        # Single character substitutions
        for i, char in enumerate(word):
            if char in self.PHONETIC_MAP:
                for replacement in self.PHONETIC_MAP[char]:
                    new_word = word[:i] + replacement + word[i+1:]
                    mutations.add(new_word)
        
        # Common phonetic patterns
        replacements = [
            ('ph', 'f'),
            ('ough', 'o'),
            ('tion', 'shun'),
            ('sion', 'shun'),
            ('igh', 'y'),
            ('oo', 'u'),
            ('ea', 'ee'),
        ]
        
        for old, new in replacements:
            if old in word.lower():
                new_word = word.replace(old, new)
                mutations.add(new_word)
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
