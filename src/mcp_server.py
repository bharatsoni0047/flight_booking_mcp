from fastmcp import FastMCP
from flights import search_flights

mcp = FastMCP("Flight Search")


@mcp.tool
def find_flights(origin: str, destination: str, travel_date: str) -> list[dict]:
    """Find sample flights for a route and date."""
    return search_flights(origin, destination, travel_date)


if __name__ == "__main__":
    mcp.run()