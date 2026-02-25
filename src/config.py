"""Configuration management for WordlistGenerator."""

import json
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict, field


@dataclass
class GeneratorConfig:
    """Configuration for word generation strategies."""
    
    enabled: bool = True
    model: str = "gpt-3.5-turbo"
    temperature: float = 0.7
    max_tokens: int = 2000
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class MutationConfig:
    """Configuration for mutation strategies."""
    
    leet_enabled: bool = True
    leet_max_replacements: int = 5
    case_enabled: bool = True
    case_max_variations: int = 3
    phonetic_enabled: bool = False
    keyboard_enabled: bool = True
    special_char_enabled: bool = True
    special_char_positions: list = field(default_factory=lambda: ["left", "right", "random"])
    special_char_count: int = 2
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class Config:
    """Main configuration class."""
    
    # Basic settings
    output_file: str = "wordlist.txt"
    output_format: str = "txt"  # txt, json, csv
    deduplicate: bool = True
    min_length: int = 4
    max_length: int = 20
    max_words: int = 1000000
    batch_size: int = 100000
    
    # Generator settings
    generator: GeneratorConfig = field(default_factory=GeneratorConfig)
    mutations: MutationConfig = field(default_factory=MutationConfig)
    
    # Language settings
    languages: list = field(default_factory=lambda: ["en", "tr"])
    include_numbers: bool = True
    include_special_chars: bool = True
    
    # Performance
    threads: int = 4
    gpu_enabled: bool = False
    cache_enabled: bool = True
    
    # Context
    industry: Optional[str] = None  # tech, finance, education, etc.
    company_name: Optional[str] = None
    target_type: str = "general"  # corporate, startup, education, finance
    
    # AI Settings
    openai_api_key: Optional[str] = None
    use_ai: bool = True
    ai_provider: str = "openai"  # openai, local
    
    @classmethod
    def from_file(cls, config_path: str) -> "Config":
        """Load config from JSON file."""
        with open(config_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        gen_data = data.pop("generator", {})
        mut_data = data.pop("mutations", {})
        
        generator = GeneratorConfig(**gen_data)
        mutations = MutationConfig(**mut_data)
        
        return cls(
            generator=generator,
            mutations=mutations,
            **data
        )
    
    def save(self, path: str) -> None:
        """Save config to JSON file."""
        data = {
            "output_file": self.output_file,
            "output_format": self.output_format,
            "deduplicate": self.deduplicate,
            "min_length": self.min_length,
            "max_length": self.max_length,
            "max_words": self.max_words,
            "batch_size": self.batch_size,
            "generator": self.generator.to_dict(),
            "mutations": self.mutations.to_dict(),
            "languages": self.languages,
            "include_numbers": self.include_numbers,
            "include_special_chars": self.include_special_chars,
            "threads": self.threads,
            "gpu_enabled": self.gpu_enabled,
            "cache_enabled": self.cache_enabled,
            "industry": self.industry,
            "company_name": self.company_name,
            "target_type": self.target_type,
            "use_ai": self.use_ai,
            "ai_provider": self.ai_provider,
        }
        
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
