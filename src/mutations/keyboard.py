"""Keyboard pattern mutation strategy."""

from typing import Set
from .base import MutationStrategy
from ..utils import PatternUtils


class KeyboardMutation(MutationStrategy):
    """Generate variations based on keyboard patterns."""
    
    def __init__(self, config: dict = None):
        """Initialize keyboard mutation."""
        super().__init__(config)
        self.keyboard_type = self.config.get("keyboard_type", "qwerty")
    
    def mutate(self, word: str) -> Set[str]:
        """Generate keyboard-pattern variations."""
        if not self.is_enabled():
            return {word}
        
        mutations = {word}
        
        # Adjacent key substitutions (spatial proximity on keyboard)
        adjacent_keys = {
            'a': ['q', 's', 'w'],
            'b': ['v', 'g', 'h', 'n'],
            'c': ['x', 'd', 'f', 'v'],
            'd': ['s', 'e', 'r', 'f', 'c', 'x'],
            'e': ['w', 'r', 'd'],
            'f': ['d', 'r', 't', 'g', 'v', 'c'],
            'g': ['f', 't', 'y', 'h', 'b', 'v'],
            'h': ['g', 'y', 'u', 'j', 'n', 'b'],
            'i': ['u', 'o', 'k'],
            'j': ['h', 'u', 'i', 'k', 'm', 'n'],
            'k': ['j', 'i', 'o', 'l', 'm'],
            'l': ['k', 'o', 'p'],
            'm': ['n', 'j', 'k'],
            'n': ['b', 'h', 'j', 'm'],
            'o': ['i', 'p', 'l', 'k'],
            'p': ['o', 'l'],
            'q': ['w', 'a'],
            'r': ['e', 't', 'f', 'd'],
            's': ['a', 'w', 'e', 'd', 'x'],
            't': ['r', 'y', 'g', 'f'],
            'u': ['y', 'i', 'j', 'h'],
            'v': ['c', 'f', 'g', 'b'],
            'w': ['q', 'e', 's', 'a'],
            'x': ['z', 's', 'd', 'c'],
            'y': ['t', 'u', 'h', 'g'],
            'z': ['x', 's'],
        }
        
        # Generate substitutions
        for i, char in enumerate(word):
            if char.lower() in adjacent_keys:
                for adj_char in adjacent_keys[char.lower()]:
                    new_word = word[:i] + (adj_char.upper() if char.isupper() else adj_char) + word[i+1:]
                    mutations.add(new_word)
        
        # Keyboard walks (sequences of adjacent keys)
        walks = PatternUtils.get_keyboard_walks(self.keyboard_type, length=3)
        mutations.update(walks)
        
        # Limit mutations
        if len(mutations) > self.get_max_mutations():
            mutations = set(list(mutations)[:self.get_max_mutations()])
        
        return mutations
