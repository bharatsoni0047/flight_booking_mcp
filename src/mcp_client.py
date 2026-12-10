import asyncio
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


async def main():
    transport = PythonStdioTransport(
        "src/mcp_server.py"
    )

    async with Client(transport) as client:
        result = await client.call_tool(
            "find_flights",
            {
                "origin": input("Origin airport code (e.g., DEL): ").strip().upper(),
                "destination": input("Destination airport code (e.g., BLR): ").strip().upper(),
                "travel_date": input("Travel date (YYYY-MM-DD): ").strip(),
            },
        )

        for flight in result.data:
            print(
                f"{flight['airline']} | "
                f"{flight['departure']}–{flight['arrival']} | "
                f"₹{flight['price_inr']}"
            )


if __name__ == "__main__":
    asyncio.run(main())