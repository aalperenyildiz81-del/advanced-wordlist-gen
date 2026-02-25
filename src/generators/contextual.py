"""Contextual word generator."""

from typing import Set, Optional, List
from .base import BaseGenerator
from ..utils import LanguageUtils


class ContextualGenerator(BaseGenerator):
    """Generate contextual and industry-specific words."""
    
    # Industry-specific word bases
    INDUSTRY_WORDS = {
        "tech": [
            "tech", "system", "server", "database", "cloud", "data", "api",
            "app", "code", "deploy", "script", "backend", "frontend", "devops"
        ],
        "finance": [
            "finance", "bank", "wallet", "account", "transfer", "payment", "crypto",
            "trade", "invest", "portfolio", "asset", "fund", "credit"
        ],
        "education": [
            "education", "school", "student", "grade", "course", "learn", "exam",
            "campus", "professor", "lecture", "assignment", "study"
        ],
        "healthcare": [
            "health", "medical", "patient", "doctor", "hospital", "medicine", "clinic",
            "disease", "treatment", "diagnosis", "pharmacy"
        ],
        "ecommerce": [
            "store", "shop", "cart", "checkout", "product", "catalog", "inventory",
            "order", "payment", "shipping", "discount", "deal"
        ],
    }
    
    # Position patterns
    POSITION_PATTERNS = {
        "left": ["admin_", "sys_", "test_", "dev_", "prod_", "root_"],
        "right": ["_admin", "_sys", "_user", "_temp", "_new", "_old"],
        "both": ["admin_{}_admin", "sys_{}_sys"],
    }
    
    # Turkish-English combinations
    TURKISH_WORDS = [
        "şifre", "kullanıcı", "giriş", "sistem", "yönetici", "portal",
        "hesap", "veri", "erişim", "kontrol", "test", "sınay"
    ]
    
    def __init__(self, config: dict = None):
        """Initialize contextual generator."""
        super().__init__(config)
    
    def generate(
        self,
        words: list = None,
        industry: Optional[str] = None,
        company_name: Optional[str] = None,
        languages: Optional[List[str]] = None
    ) -> Set[str]:
        """Generate contextual words.
        
        Args:
            words: Input words
            industry: Target industry
            company_name: Company name for context
            languages: Languages to include (en, tr, etc)
            
        Returns:
            Set of contextual variations
        """
        if not self.is_enabled():
            return set()
        
        generated = set()
        languages = languages or ["en", "tr"]
        
        # Generate industry-specific words
        if industry and industry in self.INDUSTRY_WORDS:
            generated.update(self._generate_industry_context(industry, words))
        
        # Generate company-specific words
        if company_name:
            generated.update(self._generate_company_context(company_name))
        
        # Generate language-mixed words
        if "tr" in languages and "en" in languages:
            generated.update(self._generate_language_mix(words or []))
        
        # Generate position-based variations
        if words:
            for word in words:
                generated.update(self._generate_position_variations(word))
        
        return generated
    
    def _generate_industry_context(self, industry: str, base_words: Optional[list]) -> Set[str]:
        """Generate industry-specific context."""
        context_words = set()
        industry_terms = self.INDUSTRY_WORDS.get(industry, [])
        context_words.update(industry_terms)
        
        if base_words:
            for word in base_words:
                for term in industry_terms:
                    context_words.add(f"{word}{term}")
                    context_words.add(f"{term}{word}")
        
        return context_words
    
    def _generate_company_context(self, company_name: str) -> Set[str]:
        """Generate company-specific context."""
        company_words = set()
        company_lower = company_name.lower()
        
        # Direct usage
        company_words.add(company_lower)
        company_words.add(company_name)
        
        # Abbreviations
        if len(company_name) > 2:
            company_words.add(company_name[:3].lower())
        
        # With common suffixes
        for suffix in ["admin", "sys", "user", "team", "dev", "prod"]:
            company_words.add(f"{company_lower}{suffix}")
            company_words.add(f"{suffix}{company_lower}")
        
        return company_words
    
    def _generate_language_mix(self, base_words: list) -> Set[str]:
        """Generate Turkish-English mixed words."""
        mixed = set()
        
        turkish = self.TURKISH_WORDS
        english = base_words or ["user", "pass", "admin", "system"]
        
        for en_word in english[:5]:
            for tr_word in turkish[:5]:
                mixed.add(f"{en_word}{tr_word}")
                mixed.add(f"{tr_word}{en_word}")
                mixed.add(f"{en_word}_{tr_word}")
                mixed.add(f"{tr_word}_{en_word}")
        
        return mixed
    
    def _generate_position_variations(self, word: str) -> Set[str]:
        """Generate variations with position patterns."""
        variations = set()
        
        # Left position
        for pattern in self.POSITION_PATTERNS.get("left", [])[:3]:
            variations.add(f"{pattern}{word}")
        
        # Right position
        for pattern in self.POSITION_PATTERNS.get("right", [])[:3]:
            variations.add(f"{word}{pattern}")
        
        return variations
