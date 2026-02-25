"""Base generator class."""

from abc import ABC, abstractmethod
from typing import Set
import logging


logger = logging.getLogger(__name__)


class BaseGenerator(ABC):
    """Abstract base class for word generators."""
    
    def __init__(self, config: dict = None):
        """Initialize generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config or {}
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @abstractmethod
    def generate(self, words: list = None) -> Set[str]:
        """Generate words.
        
        Args:
            words: Input words or prompts
            
        Returns:
            Set of generated words
        """
        pass
    
    def is_enabled(self) -> bool:
        """Check if generator is enabled."""
        return self.config.get("enabled", True)
    
    def get_batch_size(self) -> int:
        """Get batch processing size."""
        return self.config.get("batch_size", 100)
