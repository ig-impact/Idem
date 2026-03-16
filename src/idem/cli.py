from pathlib import Path

import typer
from rich import print

app = typer.Typer()


@app.command()
def diff(base: Path, target: Path):
    print(f"Comparing {base.absolute()} with {target.absolute()}")


@app.command()
def version():
    print("9999")
