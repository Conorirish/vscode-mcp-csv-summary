import csv
from pathlib import Path
from typing_extensions import TypedDict
from mcp.server.fastmcp import FastMCP

server = FastMCP("CSV Summary")

class Summary(TypedDict):
    columns: list[str]
    rows: int
    blank_cells: int


@server.tool()
def summarize_sample() -> Summary:
    """Summarize the bundled synthetic inventory CSV."""
    with Path(__file__).with_name("sample.csv").open(encoding="utf-8", newline="") as stream:
        columns, *rows = csv.reader(stream)
    return {"columns": columns, "rows": len(rows),
            "blank_cells": sum(not cell.strip() for row in rows for cell in row)}


if __name__ == "__main__":
    server.run(transport="stdio")
