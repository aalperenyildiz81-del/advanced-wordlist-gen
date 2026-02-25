"""Utility functions for wordlist generation."""

import re
import hashlib
from typing import Set, List, Tuple, Optional
from pathlib import Path
import json
import logging


logger = logging.getLogger(__name__)


class TextUtils:
    """Text manipulation utilities."""
    
    TURKISH_LOWER = "çğıöşüabcdefghijklmnopqrstuvwxyz"
    TURKISH_UPPER = "ÇĞIÖŞÜABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    @staticmethod
    def extract_words(text: str) -> Set[str]:
        """Extract words from text or mixed content."""
        # Match words, numbers, and hyphenated combinations
        words = re.findall(r'[\w\-\.\'\"]+', text.lower())
        return {w.strip("'\".-") for w in words if len(w) > 0}
    
    @staticmethod
    def is_valid_word(word: str, min_len: int = 1, max_len: int = 100) -> bool:
        """Check if word meets length criteria."""
        return min_len <= len(word) <= max_len
    
    @staticmethod
    def remove_special_chars(word: str) -> str:
        """Remove special characters from word."""
        return re.sub(r'[^\w\-]', '', word)
    
    @staticmethod
    def split_compound_words(word: str) -> Set[str]:
        """Split compound words into components."""
        parts = re.split(r'[-_\s]', word)
        return {p for p in parts if p}
    
    @staticmethod
    def to_turkish_case(word: str, uppercase: bool = False) -> str:
        """Convert to Turkish case (respecting Turkish characters)."""
        if uppercase:
            return word.translate(str.maketrans(TextUtils.TURKISH_LOWER, TextUtils.TURKISH_UPPER))
        return word.lower()


class PatternUtils:
    """Pattern detection and generation utilities."""
    
    # Common keyboard patterns
    KEYBOARD_PATTERNS = {
        "qwerty": ["qwerty", "asdfgh", "zxcvbn", "qazwsx", "12345", "67890"],
        "azerty": ["azerty", "qsdfgh", "wxcvbn"],
        "dvorak": ["aoeuhtns", "dhtns", ",.pyfgcrl"],
    }
    
    # Common prefix/suffix patterns
    PATTERNS = {
        "admin_patterns": ["admin", "administrator", "adm", "admn"],
        "portal_patterns": ["portal", "panel", "dashboard", "console"],
        "login_patterns": ["login", "signin", "signon", "auth", "access"],
        "system_patterns": ["system", "sys", "core", "main"],
        "secure_patterns": ["secure", "secure", "locked", "protected"],
        "api_patterns": ["api", "endpoint", "service", "gateway"],
    }
    
    @staticmethod
    def get_keyboard_walks(keyboard_type: str = "qwerty", length: int = 3) -> List[str]:
        """Generate keyboard walk patterns."""
        patterns = PatternUtils.KEYBOARD_PATTERNS.get(keyboard_type, [])
        result = []
        for pattern in patterns:
            for i in range(len(pattern) - length + 1):
                result.append(pattern[i:i+length])
        return result
    
    @staticmethod
    def get_contextual_patterns(context: str = "general") -> List[str]:
        """Get patterns based on context."""
        return PatternUtils.PATTERNS.get(f"{context}_patterns", [])


class StatUtils:
    """Statistics and analytics utilities."""
    
    @staticmethod
    def calculate_entropy(wordlist: Set[str]) -> float:
        """Calculate entropy of wordlist."""
        if not wordlist:
            return 0.0
        
        total = len(wordlist)
        freq_map = {}
        
        for word in wordlist:
            freq_map[word] = freq_map.get(word, 0) + 1
        
        entropy = 0.0
        for freq in freq_map.values():
            p = freq / total
            entropy -= p * (p ** 0.5)
        
        return entropy
    
    @staticmethod
    def estimate_coverage(wordlist: Set[str], target_size: int = 1000000) -> float:
        """Estimate wordlist coverage percentage."""
        if target_size == 0:
            return 0.0
        return min(100.0, (len(wordlist) / target_size) * 100)
    
    @staticmethod
    def get_wordlist_stats(wordlist: Set[str]) -> dict:
        """Get comprehensive wordlist statistics."""
        lengths = [len(w) for w in wordlist]
        
        return {
            "total_words": len(wordlist),
            "min_length": min(lengths) if lengths else 0,
            "max_length": max(lengths) if lengths else 0,
            "avg_length": sum(lengths) / len(lengths) if lengths else 0,
            "entropy": StatUtils.calculate_entropy(wordlist),
            "unique_chars": len(set(''.join(wordlist))),
        }


class FileUtils:
    """File I/O utilities."""
    
    @staticmethod
    def save_wordlist(wordlist: Set[str], filepath: str, format: str = "txt"):
        """Save wordlist in various formats."""
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        if format == "json":
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(sorted(list(wordlist)), f, ensure_ascii=False, indent=2)
        
        elif format == "csv":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("word,length,entropy\n")
                for word in sorted(wordlist):
                    f.write(f"{word},{len(word)},0\n")
        
        else:  # txt format
            with open(filepath, 'a', encoding='utf-8') as f:
                for word in sorted(wordlist):
                    f.write(f"{word}\n")
    
    @staticmethod
    def load_wordlist(filepath: str, format: str = "txt") -> Set[str]:
        """Load wordlist from file."""
        wordlist = set()
        filepath = Path(filepath)
        
        if not filepath.exists():
            return wordlist
        
        if format == "json":
            with open(filepath, 'r', encoding='utf-8') as f:
                wordlist = set(json.load(f))
        
        elif format == "csv":
            with open(filepath, 'r', encoding='utf-8') as f:
                next(f)  # skip header
                for line in f:
                    word = line.split(',')[0].strip()
                    if word:
                        wordlist.add(word)
        
        else:  # txt format
            with open(filepath, 'r', encoding='utf-8') as f:
                wordlist = {line.strip() for line in f if line.strip()}
        
        return wordlist
    
    @staticmethod
    def calculate_file_size(wordlist: Set[str]) -> Tuple[int, str]:
        """Calculate approximate file size for wordlist."""
        avg_word_length = sum(len(w) for w in wordlist) / len(wordlist) if wordlist else 0
        total_bytes = int(len(wordlist) * (avg_word_length + 1))  # +1 for newline
        
        for unit in ['B', 'KB', 'MB', 'GB']:
            if total_bytes < 1024:
                return total_bytes, unit
            total_bytes /= 1024
        
        return total_bytes, 'TB'


class CacheUtils:
    """Caching utilities."""
    
    @staticmethod
    def get_hash(data: str) -> str:
        """Generate hash for data."""
        return hashlib.md5(data.encode()).hexdigest()
    
    @staticmethod
    def save_cache(cache_dir: str, key: str, data: Set[str]) -> None:
        """Save data to cache."""
        cache_path = Path(cache_dir)
        cache_path.mkdir(parents=True, exist_ok=True)
        
        cache_file = cache_path / f"{key}.cache"
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(list(data), f, ensure_ascii=False)
    
    @staticmethod
    def load_cache(cache_dir: str, key: str) -> Optional[Set[str]]:
        """Load data from cache."""
        cache_file = Path(cache_dir) / f"{key}.cache"
        
        if cache_file.exists():
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    return set(json.load(f))
            except Exception as e:
                logger.warning(f"Failed to load cache: {e}")
        
        return None


class LanguageUtils:
    """Language-specific utilities."""
    
    TURKISH_CHARS = {'ç', 'ğ', 'ı', 'ö', 'ş', 'ü', 'Ç', 'Ğ', 'I', 'Ö', 'Ş', 'Ü'}
    ENGLISH_CHARS = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    
    @staticmethod
    def mix_languages(english_words: List[str], turkish_words: List[str]) -> List[str]:
        """Create Turkish-English mixed words."""
        mixed = []
        for en in english_words:
            for tr in turkish_words:
                mixed.append(f"{en}{tr}")
                mixed.append(f"{tr}{en}")
        return mixed
    
    @staticmethod
    def detect_language(word: str) -> str:
        """Detect primary language of word."""
        turkish_count = sum(1 for c in word if c.lower() in LanguageUtils.TURKISH_CHARS)
        english_count = sum(1 for c in word if c.lower() in LanguageUtils.ENGLISH_CHARS)
        
        if turkish_count > english_count:
            return "tr"
        elif english_count > turkish_count:
            return "en"
        return "mixed"
