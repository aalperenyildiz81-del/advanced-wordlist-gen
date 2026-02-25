"""Core wordlist generator engine."""

from typing import Set, List, Optional, Dict, Any
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging
from pathlib import Path
from tqdm import tqdm
import json
import time

from .config import Config
from .utils import FileUtils, StatUtils, CacheUtils, TextUtils
from .mutations import (
    LeetMutation, CaseMutation, PhoneticMutation,
    KeyboardMutation, SpecialCharMutation, CombinationMutation
)
from .generators import GPTGenerator, PatternGenerator, ContextualGenerator
from .plugins import PluginManager


logger = logging.getLogger(__name__)


class WordlistGenerator:
    """Advanced wordlist generator engine."""
    
    def __init__(self, config: Config):
        """Initialize generator.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.wordlist: Set[str] = set()
        self.plugin_manager = PluginManager()
        self.cache_dir = ".cache"
        self.statistics = {}
        
        # Initialize mutations
        self.mutations = []
        self._initialize_mutations()
        
        # Initialize generators
        self.generators = []
        self._initialize_generators()
        
        logger.info("WordlistGenerator initialized")
    
    def _initialize_mutations(self) -> None:
        """Initialize mutation strategies."""
        mutation_config = self.config.mutations
        
        if mutation_config.leet_enabled:
            self.mutations.append(LeetMutation({
                "enabled": True,
                "max_replacements": mutation_config.leet_max_replacements
            }))
        
        if mutation_config.case_enabled:
            self.mutations.append(CaseMutation({
                "enabled": True,
                "max_variations": mutation_config.case_max_variations
            }))
        
        if mutation_config.phonetic_enabled:
            self.mutations.append(PhoneticMutation({"enabled": True}))
        
        if mutation_config.keyboard_enabled:
            self.mutations.append(KeyboardMutation({"enabled": True}))
        
        if mutation_config.special_char_enabled:
            self.mutations.append(SpecialCharMutation({
                "enabled": True,
                "positions": mutation_config.special_char_positions,
                "max_chars": mutation_config.special_char_count
            }))
        
        self.mutations.append(CombinationMutation({"enabled": True}))
        
        logger.info(f"Initialized {len(self.mutations)} mutation strategies")
    
    def _initialize_generators(self) -> None:
        """Initialize word generators."""
        self.generators.append(PatternGenerator({"enabled": True}))
        self.generators.append(ContextualGenerator({"enabled": True}))
        
        if self.config.use_ai and self.config.openai_api_key:
            try:
                self.generators.append(GPTGenerator(
                    self.config.openai_api_key,
                    {
                        "enabled": True,
                        "model": self.config.generator.model,
                        "temperature": self.config.generator.temperature,
                    }
                ))
            except Exception as e:
                logger.warning(f"Failed to initialize GPT generator: {e}")
        
        logger.info(f"Initialized {len(self.generators)} generators")
    
    def generate_from_words(self, input_words: List[str]) -> None:
        """Generate wordlist from input words.
        
        Args:
            input_words: List of input words
        """
        logger.info(f"Starting generation from {len(input_words)} words")
        
        # Add input words
        self.wordlist.update(input_words)
        
        # Generate from pattern generator
        pattern_gen = self.generators[0]
        self.wordlist.update(pattern_gen.generate(input_words))
        
        # Generate from contextual generator
        contextual_gen = self.generators[1]
        self.wordlist.update(contextual_gen.generate(
            input_words,
            industry=self.config.industry,
            company_name=self.config.company_name,
            languages=self.config.languages
        ))
        
        # Generate from GPT if available
        if len(self.generators) > 2:
            gpt_gen = self.generators[2]
            self.wordlist.update(gpt_gen.generate(
                input_words,
                industry=self.config.industry
            ))
        
        logger.info(f"After generation: {len(self.wordlist)} words")
    
    def apply_mutations(self) -> None:
        """Apply all mutation strategies."""
        logger.info("Applying mutations...")
        
        original_count = len(self.wordlist)
        
        with ThreadPoolExecutor(max_workers=self.config.threads) as executor:
            futures = []
            
            for mutation in self.mutations:
                if mutation.is_enabled():
                    future = executor.submit(
                        mutation.batch_mutate,
                        self.wordlist.copy()
                    )
                    futures.append(future)
            
            for future in tqdm(as_completed(futures), total=len(futures), desc="Applying mutations"):
                try:
                    mutations = future.result()
                    self.wordlist.update(mutations)
                    
                    if len(self.wordlist) > self.config.max_words:
                        logger.warning(f"Reached max words limit: {self.config.max_words}")
                        self.wordlist = set(list(self.wordlist)[:self.config.max_words])
                        break
                except Exception as e:
                    logger.error(f"Mutation failed: {e}")
        
        logger.info(f"After mutations: {original_count} -> {len(self.wordlist)} words")
    
    def filter_wordlist(self) -> None:
        """Filter wordlist based on criteria."""
        logger.info("Filtering wordlist...")
        
        original_count = len(self.wordlist)
        
        # Filter by length
        self.wordlist = {
            word for word in self.wordlist
            if self.config.min_length <= len(word) <= self.config.max_length
        }
        
        # Deduplicate
        if self.config.deduplicate:
            self.wordlist = set(self.wordlist)
        
        # Remove numbers if disabled
        if not self.config.include_numbers:
            self.wordlist = {
                word for word in self.wordlist
                if not any(c.isdigit() for c in word)
            }
        
        logger.info(f"After filtering: {original_count} -> {len(self.wordlist)} words")
    
    def generate_complete(
        self,
        input_words: List[str],
        save_file: bool = True
    ) -> Set[str]:
        """Complete generation pipeline.
        
        Args:
            input_words: Input words
            save_file: Whether to save to file
            
        Returns:
            Final wordlist
        """
        start_time = time.time()
        
        logger.info("=" * 50)
        logger.info("Starting complete wordlist generation")
        logger.info("=" * 50)
        
        # Generate from words
        self.generate_from_words(input_words)
        
        # Apply mutations
        self.apply_mutations()
        
        # Filter
        self.filter_wordlist()
        
        # Calculate statistics
        self.statistics = StatUtils.get_wordlist_stats(self.wordlist)
        
        # Save if requested
        if save_file:
            self.save_wordlist()
        
        elapsed = time.time() - start_time
        self._print_summary(elapsed)
        
        return self.wordlist
    
    def save_wordlist(self) -> None:
        """Save wordlist to file."""
        logger.info(f"Saving wordlist to {self.config.output_file}...")
        
        FileUtils.save_wordlist(
            self.wordlist,
            self.config.output_file,
            format=self.config.output_format
        )
        
        file_size, unit = FileUtils.calculate_file_size(self.wordlist)
        logger.info(f"Saved {len(self.wordlist)} words (~{file_size:.2f} {unit})")
    
    def load_wordlist(self, filepath: str) -> None:
        """Load wordlist from file.
        
        Args:
            filepath: Path to wordlist file
        """
        logger.info(f"Loading wordlist from {filepath}...")
        self.wordlist = FileUtils.load_wordlist(filepath, self.config.output_format)
        logger.info(f"Loaded {len(self.wordlist)} words")
    
    def export_statistics(self, filepath: str = None) -> None:
        """Export statistics to file.
        
        Args:
            filepath: Optional filepath (default: stats.json)
        """
        filepath = filepath or "statistics.json"
        
        stats_data = {
            "total_words": len(self.wordlist),
            "config": self.config.to_dict(),
            "statistics": self.statistics,
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(stats_data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Statistics exported to {filepath}")
    
    def _print_summary(self, elapsed_time: float) -> None:
        """Print generation summary."""
        print("\n" + "=" * 50)
        print("WORDLIST GENERATION SUMMARY")
        print("=" * 50)
        print(f"Total words: {len(self.wordlist):,}")
        print(f"Min length: {self.statistics.get('min_length', 0)}")
        print(f"Max length: {self.statistics.get('max_length', 0)}")
        print(f"Avg length: {self.statistics.get('avg_length', 0):.2f}")
        print(f"Unique chars: {self.statistics.get('unique_chars', 0)}")
        print(f"Entropy: {self.statistics.get('entropy', 0):.4f}")
        
        file_size, unit = FileUtils.calculate_file_size(self.wordlist)
        print(f"Est. file size: {file_size:.2f} {unit}")
        
        print(f"Output file: {self.config.output_file}")
        print(f"Elapsed time: {elapsed_time:.2f}s")
        print("=" * 50 + "\n")
