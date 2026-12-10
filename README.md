# Flight Search MCP

A small MCP project that searches sample flights by route and date.

## Setup

```powershell
uv sync
```

## Run the client

```powershell
uv run python src/mcp_client.py
```

Enter origin, destination, and travel date when prompted.

## Inspect the MCP server

```powershell
uv run fastmcp dev inspector src/mcp_server.py
```

## Run tests

```powershell
uv run python -m pytest
```

This MVP uses sample flight data. It searches flights only; it does not book them.