import os
import typer
from rich.console import Console
from rich.markdown import Markdown
from dotenv import load_dotenv
from pathlib import Path
from src.reviewer import generate_self_review

# Load environment variables from .env file
load_dotenv()

app = typer.Typer()
console = Console()

@app.command()
def generate(
    data_dir: str = typer.Option("data", help="Directory containing markdown notes"),
    output_file: str = typer.Option("draft_review.md", help="Output file for the generated review")
):
    """
    Generates a self-review from markdown files in the specified directory.
    """
    console.print(f"[bold blue]Scanning {data_dir} for notes...[/bold blue]")
    
    data_path = Path(data_dir)
    if not data_path.exists() or not data_path.is_dir():
        console.print(f"[bold red]Error: Directory '{data_dir}' not found.[/bold red]")
        raise typer.Exit(code=1)

    notes = []
    files_read = 0
    
    for file_path in data_path.glob("*.md"):
        try:
            content = file_path.read_text(encoding="utf-8")
            notes.append(f"File: {file_path.name}\n{content}")
            files_read += 1
            console.print(f"Loaded: {file_path.name}")
        except Exception as e:
            console.print(f"[yellow]Warning: Could not read {file_path.name}: {e}[/yellow]")

    if files_read == 0:
        console.print(f"[bold yellow]No markdown files found in {data_dir}.[/bold yellow]")
        raise typer.Exit(code=1)

    console.print("[bold green]Generating review... (this may take a moment)[/bold green]")
    
    review_content = generate_self_review(notes)
    
    if review_content.startswith("Error"):
        console.print(f"[bold red]{review_content}[/bold red]")
        raise typer.Exit(code=1)

    # Save to file
    output_path = Path(output_file)
    output_path.write_text(review_content, encoding="utf-8")
    
    console.print(f"[bold green]Success! Review draft saved to {output_file}[/bold green]")
    console.print(Markdown(review_content))

if __name__ == "__main__":
    app()
