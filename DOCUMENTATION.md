# Advanced Wordlist Generator - Full Documentation

## Table of Contents
1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [Command Line Interface](#command-line-interface)
4. [Configuration](#configuration)
5. [Usage Examples](#usage-examples)
6. [Advanced Features](#advanced-features)
7. [API Reference](#api-reference)
8. [Troubleshooting](#troubleshooting)
9. [Performance Tuning](#performance-tuning)

---

## Installation

### Prerequisites
- Python 3.8+
- pip or conda package manager

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: (Optional) Set Up API Key
```bash
# Copy the template file
cp .env.template .env

# Edit .env with your OpenAI API key
echo "OPENAI_API_KEY=sk-your-key-here" >> .env
```

### Step 3: Verify Installation
```bash
python wordlist.py version
```

---

## Quick Start

### Minimal Example
```bash
python wordlist.py generate -w "admin"
```

This generates a wordlist for "admin" with default settings and saves to `wordlist.txt`.

### Common Examples

```bash
# Multiple words
python wordlist.py generate -w "admin user password"

# Comma-separated
python wordlist.py generate -w "admin,user,password"

# With company context
python wordlist.py generate -w "admin" --company "MyCompany"

# With specific industry
python wordlist.py generate -w "account" --industry "finance"

# Custom length
python wordlist.py generate -w "password" --min-length 8 --max-length 16

# Different output format
python wordlist.py generate -w "admin" --format json -o wordlist.json
```

---

## Command Line Interface

### Main Command
```bash
python wordlist.py generate [OPTIONS]
```

### Required Options
- `-w, --words TEXT`: Input words (space or comma-separated) **[REQUIRED]**

### Output Options
- `-o, --output TEXT`: Output file name (default: `wordlist.txt`)
- `--format TEXT`: Output format - `txt`, `json`, or `csv` (default: `txt`)

### Generation Options
- `--min-length INTEGER`: Minimum word length (default: 4)
- `--max-length INTEGER`: Maximum word length (default: 20)
- `--max-words INTEGER`: Maximum total words (default: 1000000)
- `-t, --threads INTEGER`: Number of threads (default: 4)

### Context Options
- `--industry TEXT`: Target industry (`tech`, `finance`, `education`, `healthcare`, `ecommerce`)
- `--company TEXT`: Company name for context
- `--ai/--no-ai`: Enable/disable AI generation (default: `--ai`)
- `--api-key TEXT`: OpenAI API key (optional)

### Mutation Options
- `--leet/--no-leet`: Enable/disable leet speak (default: `--leet`)
- `--case/--no-case`: Enable/disable case variations (default: `--case`)
- `--special/--no-special`: Enable/disable special characters (default: `--special`)

### Debugging Options
- `-v, --verbose`: Verbose output
- `--debug`: Enable debug logging

### Configuration
```bash
# Generate template configuration
python wordlist.py config-gen --output myconfig.json

# Edit myconfig.json as needed
cat myconfig.json | grep "mutations" -A 10
```

---

## Configuration

### Configuration File Format

```json
{
  "output_file": "wordlist.txt",
  "output_format": "txt",
  "deduplicate": true,
  "min_length": 4,
  "max_length": 20,
  "max_words": 1000000,
  "batch_size": 100000,
  "generator": {
    "enabled": true,
    "model": "gpt-3.5-turbo",
    "temperature": 0.7,
    "max_tokens": 2000
  },
  "mutations": {
    "leet_enabled": true,
    "leet_max_replacements": 5,
    "case_enabled": true,
    "case_max_variations": 3,
    "phonetic_enabled": false,
    "keyboard_enabled": true,
    "special_char_enabled": true,
    "special_char_positions": ["left", "right"],
    "special_char_count": 2
  },
  "languages": ["en", "tr"],
  "include_numbers": true,
  "include_special_chars": true,
  "threads": 4,
  "cache_enabled": true,
  "industry": null,
  "company_name": null,
  "use_ai": false
}
```

### Configuration Profiles

#### Standard Profile (default_config.json)
General-purpose configuration suitable for most use cases.

#### Technology Profile (tech_config.json)
Optimized for tech companies with emphasis on:
- Industry-specific terms
- System/API patterns
- Database-related keywords

---

## Usage Examples

### Example 1: Basic Password Dictionary
```bash
python wordlist.py generate \
  -w "password123" \
  -o passwords.txt \
  --min-length 6 \
  --max-length 18 \
  --leet \
  --case \
  --special
```

### Example 2: Corporate Environment
```bash
python wordlist.py generate \
  -w "admin portal dashboard login" \
  --company "CorporateName" \
  --industry "finance" \
  -o corporate.txt \
  --format json
```

### Example 3: Penetration Testing
```bash
python wordlist.py generate \
  -w "admin user root system" \
  --industry "tech" \
  --max-words 100000 \
  --threads 8 \
  --keyboard \
  --special \
  -o pentest.txt
```

### Example 4: Multilingual Wordlist
```bash
python wordlist.py generate \
  -w "admin user portal" \
  --company "TurkishTech" \
  --languages "en tr" \
  -o multilingual.txt
```

### Example 5: All Features Enabled
```bash
python wordlist.py generate \
  -w "cybersecurity" \
  --company "SecurityCorp" \
  --industry "tech" \
  --api-key "sk-..." \
  --ai \
  --leet \
  --case \
  --special \
  --format json \
  --max-words 500000 \
  -o full_wordlist.json
```

---

## Advanced Features

### Custom Mutations

Create a custom mutation by extending `MutationStrategy`:

```python
from src.mutations.base import MutationStrategy

class MyMutation(MutationStrategy):
    def mutate(self, word: str) -> Set[str]:
        mutations = {word}
        # Your custom logic
        mutations.add(word.upper())
        mutations.add(word.lower()[::-1])  # Reverse
        return mutations

# Use it
from src.core import WordlistGenerator

generator = WordlistGenerator(config)
generator.mutations.append(MyMutation())
```

### Custom Generators

Extend `BaseGenerator` to create custom word generators:

```python
from src.generators.base import BaseGenerator

class CustomGenerator(BaseGenerator):
    def generate(self, words=None) -> Set[str]:
        generated = set()
        if words:
            for word in words:
                generated.add(word + "123")
                generated.add(word + "2024")
        return generated

# Use it
generator.generators.append(CustomGenerator())
```

### Plugin System

Create and register plugins:

```python
from src.plugins.base import PluginBase
from src.plugins.manager import PluginManager

class MyPlugin(PluginBase):
    def initialize(self, config):
        print(f"Initialized {self.name}")
    
    def execute(self, data):
        # Process data
        return processed_data

manager = PluginManager()
manager.register_plugin(MyPlugin, {"enabled": True})
result = manager.execute_plugin("my_plugin", data)
```

### Batch Processing

For large wordlists:

```python
config = Config(
    batch_size=500000,  # Process in 500k batches
    max_words=5000000,
)

generator = WordlistGenerator(config)
wordlist = generator.generate_complete(words, save_file=True)
```

### Caching

Enable caching for repeated patterns:

```python
config = Config(
    cache_enabled=True,
)

generator = WordlistGenerator(config)
# First run caches patterns
# Second run reuses cached patterns
```

---

## API Reference

### WordlistGenerator

```python
from src.core import WordlistGenerator
from src.config import Config

generator = WordlistGenerator(config)
```

#### Methods

**`generate_complete(input_words, save_file=True) -> Set[str]`**
- Complete pipeline: generate, apply mutations, filter, save
- Returns: Set of final words

**`generate_from_words(input_words) -> None`**
- Generate words from input
- Updates `self.wordlist`

**`apply_mutations() -> None`**
- Apply all enabled mutations
- Uses multi-threading

**`filter_wordlist() -> None`**
- Filter by length and other criteria

**`save_wordlist() -> None`**
- Save to configured output file

**`load_wordlist(filepath) -> None`**
- Load existing wordlist from file

**`export_statistics(filepath) -> None`**
- Export generation statistics to JSON

### Config

```python
from src.config import Config, MutationConfig, GeneratorConfig

config = Config(
    output_file="out.txt",
    min_length=4,
    max_length=20,
    mutations=MutationConfig(...),
    generator=GeneratorConfig(...),
)

# Save configuration
config.save("config.json")

# Load configuration
config = Config.from_file("config.json")
```

### Mutations

All mutations inherit from `MutationStrategy`:

```python
from src.mutations import LeetMutation, CaseMutation

leet = LeetMutation({"max_replacements": 5})
words = leet.mutate("admin")

# Batch processing
all_mutations = leet.batch_mutate({"admin", "user", "root"})
```

---

## Troubleshooting

### Issue: No module named 'X'
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: API Key Error
**Solution:**
```bash
export OPENAI_API_KEY="sk-..."
# or use --api-key flag
python wordlist.py generate -w "admin" --api-key "sk-..."
```

### Issue: Out of Memory
**Solution:**
```bash
# Reduce batch size or thread count
python wordlist.py generate -w "admin" --threads 2 --max-words 100000
```

### Issue: Slow Generation
**Solution:**
```bash
# Increase threads (use 2x CPU cores)
python wordlist.py generate -w "admin" --threads 16

# Or disable mutations
python wordlist.py generate -w "admin" --no-leet --no-special
```

### Issue: Special Characters Not Working
**Solution:**
Check that your terminal/file encoding supports UTF-8:
```bash
# Use explicit UTF-8
export PYTHONIOENCODING=utf-8
python wordlist.py generate -w "admin"
```

---

## Performance Tuning

### Memory Optimization
```bash
# Use smaller batch sizes
python wordlist.py generate -w "admin" --threads 2

# Limit output size
python wordlist.py generate -w "admin" --max-words 50000

# Disable mutations you don't need
python wordlist.py generate -w "admin" --no-leet --no-phonetic
```

### Speed Optimization
```bash
# Increase threads (ideal: CPU cores * 2)
python wordlist.py generate -w "admin" --threads 16

# Use faster mutations
python wordlist.py generate -w "admin" --no-phonetic --no-ai

# Disable caching overhead
python wordlist.py generate -w "admin"
```

### Output Optimization
```bash
# Use JSON for smaller file size
python wordlist.py generate -w "admin" --format json

# Compress output
python wordlist.py generate -w "admin" -o wordlist.txt.gz
```

---

## Statistics & Analytics

After generation, check the statistics file (`wordlist_stats.json`):

```json
{
  "total_words": 9275,
  "min_length": 4,
  "max_length": 15,
  "avg_length": 7.51,
  "unique_chars": 45,
  "entropy": 2.34,
  "quality_score": 0.87
}
```

---

## Advanced Tips

1. **Start with patterns**: Use `--no-ai` first for fast results
2. **Add AI later**: Run again with `--ai` to enhance wordlist
3. **Use industry context**: Specify `--industry` for better relevance
4. **Combine strategies**: Mix multiple input words for diversity
5. **Profile your runs**: Check timing and memory usage
6. **Save configs**: Use `config-gen` to save successful configurations

---

## Support & Contribution

For issues, feature requests, or contributions:
- Check FEATURES.md for capabilities
- Review examples.py for implementation patterns
- check QUICKSTART.md for common scenarios

---

**Advanced Wordlist Generator v2.0** - Professional-grade wordlist generation
