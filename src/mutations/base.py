"""Base mutation strategy class."""

from abc import ABC, abstractmethod
from typing import Set, Optional
import logging


logger = logging.getLogger(__name__)


class MutationStrategy(ABC):
    """Abstract base class for mutation strategies."""
    
    def __init__(self, config: Optional[dict] = None):
        """Initialize mutation strategy.
        
        Args:
            config: Configuration dictionary for the strategy
        """
        self.config = config or {}
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @abstractmethod
    def mutate(self, word: str) -> Set[str]:
        """Generate mutations of a word.
        
        Args:
            word: Input word to mutate
            
        Returns:
            Set of mutated variations
        """
        pass
    
    def batch_mutate(self, wordlist: Set[str]) -> Set[str]:
        """Apply mutations to multiple words.
        
        Args:
            wordlist: Set of words to mutate
            
        Returns:
            Set of all mutations
        """
        mutations = set()
        for word in wordlist:
            mutations.update(self.mutate(word))
        return mutations
    
    def is_enabled(self) -> bool:
        """Check if this mutation strategy is enabled."""
        return self.config.get("enabled", True)
    
    def get_max_mutations(self) -> int:
        """Get maximum number of mutations per word."""
        return self.config.get("max_mutations", 100)
