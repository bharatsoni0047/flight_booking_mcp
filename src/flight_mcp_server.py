from fastmcp import FastMCP
from flights import search_live_flights
from flights import search_live_flights, search_airports as lookup_airports


mcp = FastMCP("Flight Search")


@mcp.tool
def find_flights(origin: str, destination: str, travel_date: str) -> list[dict]:
    """Find live flight offers for a route and date."""
    return search_live_flights(origin, destination, travel_date)

@mcp.tool
def search_airports(query: str) -> list[dict]:
    """Find airport codes by city or airport name."""
    return lookup_airports(query)

if __name__ == "__main__":
    mcp.run()