"""Pattern-based word generator."""

from typing import Set, List
import re
from .base import BaseGenerator
from ..utils import PatternUtils, TextUtils


class PatternGenerator(BaseGenerator):
    """Generate words based on patterns."""
    
    def __init__(self, config: dict = None):
        """Initialize pattern generator."""
        super().__init__(config)
    
    def generate(self, words: list = None, pattern_type: str = "general") -> Set[str]:
        """Generate pattern variations.
        
        Args:
            words: Input words
            pattern_type: Type of patterns to generate
            
        Returns:
            Set of pattern-based words
        """
        if not self.is_enabled():
            return set()
        
        generated = set()
        
        # Keyboard walks
        generated.update(self._generate_keyboard_patterns())
        
        # Admin/portal patterns
        generated.update(self._generate_contextual_patterns(pattern_type))
        
        # Number patterns
        generated.update(self._generate_number_patterns())
        
        # Common sequences
        generated.update(self._generate_sequences())
        
        if words:
            for word in words:
                generated.update(self._apply_patterns(word))
        
        return generated
    
    def _generate_keyboard_patterns(self) -> Set[str]:
        """Generate keyboard walk patterns."""
        patterns = set()
        
        keyboard_rows = [
            "qwerty",
            "asdfgh",
            "zxcvbn",
            "qazwsx",
            "qweasd",
            "1234567890",
        ]
        
        for row in keyboard_rows:
            for i in range(len(row) - 2):
                patterns.add(row[i:i+3])
                patterns.add(row[i:i+4])
        
        return patterns
    
    def _generate_contextual_patterns(self, context: str = "general") -> Set[str]:
        """Generate context-specific patterns."""
        patterns = set()
        
        contexts = {
            "admin": ["admin", "administrator", "adminpanel", "admindash", "adminaccess"],
            "portal": ["portal", "portaldash", "portalaccess", "portaladmin"],
            "login": ["login", "logon", "signin", "loginadmin", "loginportal"],
            "security": ["secure", "securelogin", "secureportal", "securesystem"],
            "api": ["api", "apiadmin", "apikey", "apitoken", "apiaccess"],
        }
        
        for key in contexts:
            patterns.update(contexts.get(context, contexts["admin"]))
        
        return patterns
    
    def _generate_number_patterns(self) -> Set[str]:
        """Generate common number patterns."""
        patterns = set()
        
        # Years
        for year in range(2020, 2030):
            patterns.add(str(year))
        
        # Common sequences
        patterns.update([
            "123", "456", "789", "000", "111", "222", "333",
            "1234", "12345", "123456",
        ])
        
        return patterns
    
    def _generate_sequences(self) -> Set[str]:
        """Generate common character sequences."""
        sequences = set()
        
        # Alphabetic
        for c in 'abcdefghijklmnopqrstuvwxyz':
            sequences.add(c * 3)
            sequences.add(c * 4)
        
        # Mixed
        sequences.update([
            "abc", "def", "ghi", "jkl", "mno", "pqr", "stu",
            "vwx", "yz", "aaa", "bbb", "ccc",
        ])
        
        return sequences
    
    def _apply_patterns(self, word: str) -> Set[str]:
        """Apply patterns to a word."""
        patterns = set()
        
        # Substring extractions
        if len(word) > 3:
            patterns.add(word[:3])
            patterns.add(word[-3:])
            if len(word) > 5:
                patterns.add(word[:4])
                patterns.add(word[-4:])
        
        # Underscores between repeated letters
        patterns.add(word.replace('', '_').strip('_'))
        
        return patterns
