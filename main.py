import os
import dotenv
import typer
import time
from pathlib import Path
from google import genai
from google.genai import types
from typing_extensions import Annotated
from rich.console import Console

console = Console()
dotenv.load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
app = typer.Typer()

@app.command()
def read_file(
    file_path: Annotated[
        Path,
        typer.Argument(
            exists = True,
            dir_okay = False,
            help = "Give file name with path"
        )
    ]
):
    text = file_path.read_text()

    if text.strip() == "":
        typer.echo("The file is empty")
        raise typer.Exit(code=1)

    if not api_key:
        typer.echo("The api key is not set")
        raise typer.Exit(code=1)

    prompt = f"summarize this text and write one-third of its original length while preserving the main topics and key ideas. No special signs, just text.\n{text}"

    t1 = time.time()

    client = genai.Client(http_options=types.HttpOptions(timeout=50_000))

    with console.status("Working on it..."):
        for attempts in range(3):
            try:
                interaction = client.interactions.create(
                model = "gemini-3.5-flash-lite",
                input = prompt
                )
                break
            except Exception as e:
                if attempts == 2:
                    console.print(f"Failed 3 times. Error: {e}")
                    raise typer.Exit(code=1)
                else:
                    console.print("Failed this time, again trying...")
                    raise typer.Exit(code=1)

    t2 = time.time()
    console.print(f"Time taken = {t2-t1:.2f} seconds\n")
    console.print(interaction.output_text, markup=False)

if __name__ == "__main__":
    app()