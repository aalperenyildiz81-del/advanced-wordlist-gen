"""Example usage of advanced wordlist generator."""

from src.core import WordlistGenerator
from src.config import Config, MutationConfig


def example_basic():
    """Basic wordlist generation."""
    print("=== Basic Generation ===")
    
    config = Config(
        output_file="output/basic_wordlist.txt",
        min_length=4,
        max_length=15,
    )
    
    generator = WordlistGenerator(config)
    wordlist = generator.generate_complete(
        ["admin", "user", "password"],
        save_file=True
    )
    
    print(f"Generated {len(wordlist)} words\n")


def example_advanced():
    """Advanced generation with all features."""
    print("=== Advanced Generation ===")
    
    config = Config(
        output_file="output/advanced_wordlist.json",
        output_format="json",
        min_length=5,
        max_length=20,
        industry="tech",
        company_name="TechCorp",
        languages=["en", "tr"],
        mutations=MutationConfig(
            leet_enabled=True,
            leet_max_replacements=5,
            case_enabled=True,
            case_max_variations=3,
            keyboard_enabled=True,
            special_char_enabled=True,
            special_char_positions=["left", "right"],
        ),
        threads=4,
        use_ai=False,  # Set to True with valid API key
    )
    
    generator = WordlistGenerator(config)
    wordlist = generator.generate_complete(
        ["admin", "portal", "system"],
        save_file=True
    )
    
    print(f"Generated {len(wordlist)} words\n")


def example_industry_specific():
    """Industry-specific wordlist."""
    print("=== Finance Industry ===")
    
    config = Config(
        output_file="output/finance_wordlist.txt",
        industry="finance",
        company_name="FinanceBank",
        min_length=6,
        max_length=18,
        mutations=MutationConfig(
            leet_enabled=True,
            case_enabled=True,
            special_char_enabled=True,
        ),
    )
    
    generator = WordlistGenerator(config)
    wordlist = generator.generate_complete(
        ["account", "password", "login"],
        save_file=True
    )
    
    print(f"Generated {len(wordlist)} words\n")


def example_custom_patterns():
    """Custom pattern generation."""
    print("=== Custom Patterns ===")
    
    config = Config(
        output_file="output/patterns_wordlist.txt",
        mutations=MutationConfig(
            keyboard_enabled=True,
            special_char_enabled=True,
            special_char_positions=["left", "right", "both"],
        ),
    )
    
    generator = WordlistGenerator(config)
    wordlist = generator.generate_complete(
        ["root", "admin", "user"],
        save_file=True
    )
    
    print(f"Generated {len(wordlist)} words\n")


if __name__ == "__main__":
    import os
    os.makedirs("output", exist_ok=True)
    
    print("Advanced Wordlist Generator - Examples\n")
    
    example_basic()
    example_advanced()
    example_industry_specific()
    example_custom_patterns()
    
    print("All examples completed! Check output/ directory.")
