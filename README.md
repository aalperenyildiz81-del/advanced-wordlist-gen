# Advanced Wordlist Generator v2.0

> Innovative, intelligent, and high-performance wordlist generation tool for cybersecurity and OSINT research.

## 🚀 Features

### Core Features
- **🤖 AI-Powered Generation**: Integrate with OpenAI GPT for intelligent word generation
- **🎯 Context-Aware**: Industry-specific and corporate context generation
- **🌍 Multi-Language**: Turkish-English mixing and language-specific mutations
- **⚡ High Performance**: Multi-threaded processing with caching support
- **🔧 Extensible**: Plugin system for custom generators and mutations

### Advanced Mutations
- **Leet Speak**: a→4, e→3, i→1, o→0, s→5, and more
- **Case Variations**: All uppercase, lowercase, capitalize, camelCase, PascalCase
- **Phonetic Variations**: Sound-alike transformations
- **Keyboard Patterns**: Adjacent key substitutions and keyboard walks
- **Special Characters**: Numbers, symbols, and special character insertion
- **Combinations**: Prefix/suffix combinations, year patterns

### Generation Strategies
- **Pattern Generator**: Keyboard walks, common sequences, contextual patterns
- **Contextual Generator**: Industry-specific, company-specific, language-mixed words
- **GPT Generator**: AI-powered creative word generation

## 📋 Installation

```bash
cd advanced-wordlist-gen
pip install -r requirements.txt
```

### Environment Setup
```bash
# Create .env file with your OpenAI API key
echo "API_KEY=your_api_key_here" > .env
```

## 🎮 Quick Start

### Basic Usage
```bash
python wordlist.py generate -w "admin password" -o wordlist.txt
```

### Advanced Usage
```bash
python wordlist.py generate \
  -w "admin user portal" \
  -o wordlist.txt \
  --industry tech \
  --company "MyCompany" \
  --min-length 5 \
  --max-length 25 \
  --threads 8 \
  --api-key "sk-..."
```

### With Specific Mutations
```bash
python wordlist.py generate \
  -w "password123" \
  --leet \
  --case \
  --special \
  -o output.txt
```

## 📝 Configuration

### Global Configuration
```bash
python wordlist.py config-gen --output myconfig.json
```

### Configuration File Format
```json
{
  "output_file": "wordlist.txt",
  "output_format": "txt",
  "min_length": 4,
  "max_length": 20,
  "max_words": 1000000,
  "industry": "tech",
  "company_name": "MyCompany",
  "mutations": {
    "leet_enabled": true,
    "case_enabled": true,
    "phonetic_enabled": false,
    "keyboard_enabled": true,
    "special_char_enabled": true
  },
  "languages": ["en", "tr"],
  "use_ai": true,
  "threads": 4
}
```

## 🔧 Advanced Features

### Custom Mutation Strategies
```python
from src.mutations.base import MutationStrategy

class CustomMutation(MutationStrategy):
    def mutate(self, word: str):
        # Your custom mutation logic
        return {word.upper(), word.lower(), f"{word}123"}

generator.mutations.append(CustomMutation())
```

### Plugin System
```python
from src.plugins.base import PluginBase

class MyPlugin(PluginBase):
    def initialize(self, config):
        pass
    
    def execute(self, data):
        return data

plugin_manager.register_plugin(MyPlugin, {})
```

### Batch Processing
```python
from src.core import WordlistGenerator
from src.config import Config

config = Config(batch_size=500000)
generator = WordlistGenerator(config)
wordlist = generator.generate_complete(
    ["admin", "user", "portal"],
    save_file=True
)
```

## 📊 Output Formats

### Text Format (Default)
```
admin
administrator
admin123
admin!@#
adminpanel
...
```

### JSON Format
```json
[
  "admin",
  "administrator",
  "admin123",
  "admin!@#",
  "adminpanel"
]
```

### CSV Format
```csv
word,length,entropy
admin,5,0.0
administrator,13,2.45
admin123,8,1.23
```

## 🎯 Use Cases

### Password Dictionary Generation
```bash
python wordlist.py generate \
  -w "company password user" \
  --industry "finance" \
  --min-length 8 \
  --max-length 16 \
  --leet \
  --special
```

### Subdomain Discovery Wordlist
```bash
python wordlist.py generate \
  -w "admin api portal panel dashboard" \
  --company "target-company" \
  --keyboard \
  --special
```

### Brute Force (Ethical Testing)
```bash
python wordlist.py generate \
  -w "admin root system" \
  --industry "tech" \
  --phonetic \
  --case
```

## 📈 Performance

### Statistics
- **Words Generated**: 1M+ per minute
- **Memory Efficient**: Batch processing to manage large wordlists
- **Multi-threaded**: Configurable thread count
- **Caching**: Smart cache system for repeated patterns

### Benchmarks
```
Input: 5 words
Mutations: All enabled
Output: 500,000 words
Time: ~15 seconds
Memory: ~200MB
```

## 🔥 Advanced Examples

### Tech Industry Context
```bash
python wordlist.py generate \
  -w "api system database" \
  --industry tech \
  --company "DevOps" \
  --format json \
  --threads 8
```

### Turkish-English Mix
```bash
python wordlist.py generate \
  -w "admin user" \
  --languages en tr \
  --company "TechTurk"
```

### AI-Powered Generation
```bash
python wordlist.py generate \
  -w "cybersecurity" \
  --api-key "sk-..." \
  --input "Generate security-related words" \
  --max-words 2000000
```

## 🛠️ Troubleshooting

### API Key Issues
```bash
# Set API key as environment variable
export OPENAI_API_KEY="sk-..."

# Or use command line
python wordlist.py generate ... --api-key "sk-..."
```

### Memory Issues
```bash
# Reduce batch size
python wordlist.py generate ... --max-words 500000 --threads 2
```

### Performance
```bash
# Increase threads (use 2x core count)
python wordlist.py generate ... --threads 16
```

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional language support
- More mutation strategies
- ML-based word ranking
- Custom plugin examples
- Performance optimizations

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Credits

Built with inspiration from:
- WordlistGPT
- CeWL
- Hashcat

## 💡 Tips & Tricks

1. **Start small**: Test with 2-3 input words
2. **Use industry context**: Greatly improves relevance
3. **Enable caching**: Speeds up repeated runs
4. **Monitor resources**: Keep eye on memory usage
5. **Export statistics**: Analyze wordlist quality
6. **Combine strategies**: Mix multiple contexts
7. **Use patterns**: Keyboard patterns are very effective

## 📞 Support

For issues, questions, or suggestions:
- Create an issue on GitHub
- Check the FAQ in documentation
- Review example configurations

---

**Advanced Wordlist Generator v2.0** - Making wordlist generation intelligent, innovative, and effective. 🚀
