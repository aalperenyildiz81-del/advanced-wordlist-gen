"""Command-line interface for wordlist generator."""

import typer
from typing import Optional, List
from pathlib import Path
import logging
from rich.console import Console
from rich.panel import Panel

from .core import WordlistGenerator
from .config import Config, GeneratorConfig, MutationConfig


app = typer.Typer(help="Advanced Wordlist Generator - Innovative word generation tool")
console = Console()


def setup_logging(debug: bool = False, verbose: bool = False) -> None:
    """Setup logging."""
    level = logging.DEBUG if debug else (logging.INFO if verbose else logging.WARNING)
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


@app.command()
def generate(
    words: str = typer.Option(
        ...,
        "--words", "-w",
        help="Input words (comma-separated or space-separated)"
    ),
    output: str = typer.Option(
        "wordlist.txt",
        "--output", "-o",
        help="Output file"
    ),
    min_length: int = typer.Option(4, "--min-length", help="Minimum word length"),
    max_length: int = typer.Option(20, "--max-length", help="Maximum word length"),
    max_words: int = typer.Option(
        1000000,
        "--max-words",
        help="Maximum total words"
    ),
    industry: Optional[str] = typer.Option(
        None,
        "--industry",
        help="Target industry (tech, finance, education, healthcare, ecommerce)"
    ),
    company: Optional[str] = typer.Option(None, "--company", help="Company name"),
    threads: int = typer.Option(4, "--threads", "-t", help="Number of threads"),
    use_ai: bool = typer.Option(True, "--ai/--no-ai", help="Use AI generation"),
    api_key: Optional[str] = typer.Option(None, "--api-key", help="OpenAI API key"),
    leet: bool = typer.Option(True, "--leet/--no-leet", help="Enable leet speak"),
    case: bool = typer.Option(True, "--case/--no-case", help="Enable case variations"),
    special: bool = typer.Option(
        True,
        "--special/--no-special",
        help="Enable special characters"
    ),
    debug: bool = typer.Option(False, "--debug", help="Enable debug logging"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
    output_format: str = typer.Option(
        "txt",
        "--format",
        help="Output format (txt, json, csv)"
    ),
) -> None:
    """Generate a wordlist from input words."""
    
    setup_logging(debug, verbose)
    
    # Parse input words
    word_list = [w.strip() for w in words.replace(',', ' ').split() if w.strip()]
    
    if not word_list:
        console.print("[red]Error: No words provided[/red]")
        raise typer.Exit(1)
    
    # Create config
    config = Config(
        output_file=output,
        output_format=output_format,
        min_length=min_length,
        max_length=max_length,
        max_words=max_words,
        industry=industry,
        company_name=company,
        threads=threads,
        use_ai=use_ai,
        openai_api_key=api_key,
        mutations=MutationConfig(
            leet_enabled=leet,
            case_enabled=case,
            special_char_enabled=special
        )
    )
    
    # Display banner
    console.print(Panel(
        "Advanced Wordlist Generator v2.0",
        title="🚀 WordList GPT+",
        style="bold blue"
    ))
    
    # Display configuration
    console.print("\n[bold cyan]Configuration:[/bold cyan]")
    console.print(f"  Input words: {', '.join(word_list)}")
    console.print(f"  Output: {output} ({output_format})")
    console.print(f"  Length: {min_length}-{max_length}")
    console.print(f"  Industry: {industry or 'General'}")
    console.print(f"  Mutations: Leet={leet}, Case={case}, Special={special}")
    console.print(f"  Threads: {threads}\n")
    
    # Generate
    try:
        generator = WordlistGenerator(config)
        wordlist = generator.generate_complete(word_list, save_file=True)
        
        console.print("[green]✓ Generation complete![/green]")
        
        # Export statistics
        stats_file = Path(output).stem + "_stats.json"
        generator.export_statistics(stats_file)
        console.print(f"[cyan]Statistics saved to {stats_file}[/cyan]")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        if debug:
            import traceback
            traceback.print_exc()
        raise typer.Exit(1)


@app.command()
def config_gen(
    output_file: str = typer.Option(
        "config.json",
        "--output",
        help="Output configuration file name"
    ),
) -> None:
    """Generate a template configuration file."""
    
    config = Config()
    config.save(output_file)
    
    console.print(f"[green]✓ Configuration template saved to {output_file}[/green]")
    console.print("\n[cyan]Edit the file and use it with:[/cyan]")
    console.print(f"  advanced-wordlist generate --config {output_file}")


@app.command()
def version() -> None:
    """Show version information."""
    console.print("Advanced Wordlist Generator v2.0.0")
    console.print("Advanced intelligence for password/subdomain discovery")


def main() -> None:
    """Main entry point."""
    app()


if __name__ == "__main__":
    main()
