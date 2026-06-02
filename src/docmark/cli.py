"""Command-line interface for DocMark-CLI."""

import sys
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from docmark import __version__
from docmark.converter import DocMarkConverter

console = Console()


@click.group(invoke_without_command=True)
@click.option("--version", "-v", is_flag=True, help="Show version and exit")
@click.pass_context
def main(ctx: click.Context, version: bool) -> None:
    """🚀 DocMark-CLI: Convert documents to Markdown with ease.
    
    A powerful command-line tool for converting various document formats
    to clean, readable Markdown. Supports HTML, JSON, YAML, TOML, CSV,
    and plain text files.
    
    \b
    Examples:
        # Convert a single file
        docmark convert input.html -o output.md
        
        # Convert with custom template
        docmark convert input.json --template "# {filename}\\n\\n{content}"
        
        # Batch convert a directory
        docmark batch ./docs ./markdown --recursive
    """
    if version:
        console.print(f"[bold green]DocMark-CLI[/bold green] version {__version__}")
        return
    
    if ctx.invoked_subcommand is None:
        console.print(ctx.get_help())


@main.command()
@click.argument("input", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output", type=click.Path(path_type=Path), help="Output file path")
@click.option("-f", "--format", "format_hint", help="Input format hint (html, json, yaml, etc.)")
@click.option("-t", "--template", help="Template string for output formatting")
@click.option("--no-header", is_flag=True, help="CSV files have no header row")
@click.option("--delimiter", help="CSV delimiter character")
@click.option("--preserve-links/--no-preserve-links", default=True, help="Preserve links in HTML")
@click.option("--preserve-images/--no-preserve-images", default=True, help="Preserve images in HTML")
def convert(
    input: Path,
    output: Optional[Path],
    format_hint: Optional[str],
    template: Optional[str],
    no_header: bool,
    delimiter: Optional[str],
    preserve_links: bool,
    preserve_images: bool,
) -> None:
    """Convert a single document to Markdown.
    
    INPUT is the path to the file to convert.
    
    \b
    Examples:
        docmark convert document.html
        docmark convert data.json -o data.md
        docmark convert config.yaml --format yaml
    """
    # Build configuration
    config = {
        "parser_config": {
            "preserve_links": preserve_links,
            "preserve_images": preserve_images,
            "has_header": not no_header,
        }
    }
    
    if delimiter:
        config["parser_config"]["delimiter"] = delimiter
    
    # Create converter
    converter = DocMarkConverter(config)
    
    try:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task(f"Converting {input.name}...", total=None)
            result = converter.convert_file(input, output, template)
        
        if output:
            console.print(f"[green]✓[/green] Converted to: {output}")
        else:
            # Print to stdout
            console.print(result)
            
    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


@main.command()
@click.argument("input_dir", type=click.Path(exists=True, file_okay=False, path_type=Path))
@click.argument("output_dir", type=click.Path(file_okay=False, path_type=Path))
@click.option("-r", "--recursive", is_flag=True, help="Process subdirectories recursively")
@click.option("-e", "--extension", multiple=True, help="File extensions to process (can be used multiple times)")
@click.option("-t", "--template", help="Template string for output formatting")
@click.option("--continue-on-error", is_flag=True, help="Continue processing if a file fails")
def batch(
    input_dir: Path,
    output_dir: Path,
    recursive: bool,
    extension: tuple,
    template: Optional[str],
    continue_on_error: bool,
) -> None:
    """Batch convert all documents in a directory.
    
    INPUT_DIR is the source directory path.
    OUTPUT_DIR is the destination directory path.
    
    \b
    Examples:
        docmark batch ./documents ./markdown
        docmark batch ./src ./docs --recursive -e html -e json
    """
    converter = DocMarkConverter()
    
    extensions = list(extension) if extension else None
    
    console.print(f"[bold]Batch converting:[/bold] {input_dir}")
    console.print(f"[bold]Output directory:[/bold] {output_dir}")
    console.print()
    
    try:
        results = converter.convert_directory(
            input_dir,
            output_dir,
            recursive=recursive,
            extensions=extensions,
            template=template,
        )
        
        # Display results
        table = Table(title="Conversion Results")
        table.add_column("Input File", style="cyan")
        table.add_column("Output File", style="green")
        
        for input_path, output_path in results.items():
            table.add_row(str(input_path.name), str(output_path))
        
        console.print(table)
        console.print(f"\n[green]✓[/green] Successfully converted {len(results)} files")
        
    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


@main.command()
def formats() -> None:
    """List all supported file formats."""
    converter = DocMarkConverter()
    extensions = converter.get_supported_extensions()
    
    # Group by category
    categories = {
        "Web": [".html", ".htm", ".xhtml"],
        "Data": [".json", ".jsonc", ".json5", ".yaml", ".yml", ".toml"],
        "Tabular": [".csv", ".tsv", ".tab"],
        "Text": [".txt", ".text", ".md", ".markdown"],
    }
    
    console.print("[bold]Supported File Formats:[/bold]\n")
    
    for category, exts in categories.items():
        supported = [e for e in exts if e in extensions]
        if supported:
            console.print(f"  [cyan]{category}:[/cyan]")
            for ext in supported:
                console.print(f"    • {ext}")
    
    console.print(f"\n[dim]Total: {len(extensions)} formats supported[/dim]")


@main.command()
@click.argument("input", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output", type=click.Path(path_type=Path), help="Output file path")
def info(input: Path, output: Optional[Path]) -> None:
    """Display information about a file.
    
    INPUT is the path to the file to analyze.
    """
    converter = DocMarkConverter()
    
    ext = input.suffix.lower()
    
    console.print(f"[bold]File Information:[/bold]\n")
    console.print(f"  [cyan]Name:[/cyan] {input.name}")
    console.print(f"  [cyan]Path:[/cyan] {input}")
    console.print(f"  [cyan]Extension:[/cyan] {ext}")
    console.print(f"  [cyan]Size:[/cyan] {input.stat().st_size:,} bytes")
    
    if ext in converter.get_supported_extensions():
        console.print(f"  [green]Status:[/green] Supported format")
        
        # Try to convert and show preview
        try:
            result = converter.convert_file(input)
            preview = result[:500] + "..." if len(result) > 500 else result
            
            console.print(f"\n[bold]Preview:[/bold]\n")
            console.print(preview)
        except Exception as e:
            console.print(f"  [yellow]Warning:[/yellow] Could not preview: {e}")
    else:
        console.print(f"  [red]Status:[/red] Unsupported format")
        console.print(f"  [dim]Run 'docmark formats' to see supported formats[/dim]")


if __name__ == "__main__":
    main()
