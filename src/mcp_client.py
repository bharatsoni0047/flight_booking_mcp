import asyncio

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


async def main():
    flight_transport = PythonStdioTransport("src/flight_mcp_server.py")
    booking_transport = PythonStdioTransport("src/booking_mcp_server.py")

    async with (
        Client(flight_transport) as flight_client,
        Client(booking_transport) as booking_client,
    ):
        origin = input("Origin airport code (e.g., DEL): ").strip().upper()
        destination = input("Destination airport code (e.g., BLR): ").strip().upper()
        travel_date = input("Travel date (YYYY-MM-DD): ").strip()

        result = await flight_client.call_tool(
            "find_flights",
            {
                "origin": origin,
                "destination": destination,
                "travel_date": travel_date,
            },
        )

        flights = sorted(result.data or [], key=lambda flight: flight["price"])[:10]

        if not flights:
            print("No flights found.")
            return

        for number, flight in enumerate(flights, start=1):
            print(
                f"{number}. {flight['airline']} | "
                f"{flight['departure']}–{flight['arrival']} | "
                f"{flight['currency']} {flight['price']} | "
                f"{flight['stops']} stop(s)"
            )

        choice = input(
            "Choose a flight number for a simulated booking, or press Enter to exit: "
        ).strip()

        if not choice:
            return

        if not choice.isdigit() or not 1 <= int(choice) <= len(flights):
            print("That flight number is not in the list.")
            return

        selected_flight = flights[int(choice) - 1]

        if input("Create a simulated booking? (y/n): ").strip().lower() != "y":
            print("No booking created.")
            return

        name = input("Passenger name (use test details): ").strip()
        email = input("Passenger email: ").strip()

        if not name or not email:
            print("Name and email are required.")
            return

        passenger_result = await booking_client.call_tool(
            "passenger_details",
            {"name": name, "email": email},
        )

        booking_result = await booking_client.call_tool(
            "create_simulated_booking",
            {
                "flight": selected_flight,
                "passenger": passenger_result.data,
            },
        )

        booking = booking_result.data

        confirmation = await booking_client.call_tool(
            "simulate_confirmation",
            {"booking_id": booking["booking_id"]},
        )

        print(f"Simulated booking created: {booking['booking_id']}")
        print(confirmation.data["message"])

        if input("Send a real Gmail confirmation? (y/n): ").strip().lower() != "y":
            print("No email sent.")
            return

        flight_summary = (
            f"{selected_flight['airline']} | "
            f"{selected_flight['departure']}–{selected_flight['arrival']} | "
            f"{selected_flight['currency']} {selected_flight['price']} | "
            f"{selected_flight['stops']} stop(s)"
        )

        email_result = await booking_client.call_tool(
            "send_booking_confirmation_email",
            {
                "to_email": email,
                "booking_id": booking["booking_id"],
                "flight_summary": flight_summary,
            },
        )

        print(email_result.data)


if __name__ == "__main__":
    asyncio.run(main())