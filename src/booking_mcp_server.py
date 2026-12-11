from fastmcp import FastMCP
from email_service import send_email
from bookings import (
    cancel_booking,
    create_booking,
    get_booking_details,
    get_passenger_details,
    send_booking_confirmation,
)

mcp = FastMCP("Simulated Booking")


@mcp.tool
def passenger_details(name: str, email: str) -> dict:
    """Validate and return passenger details for a simulation."""
    return get_passenger_details(name, email)


@mcp.tool
def create_simulated_booking(flight: dict, passenger: dict) -> dict:
    """Create a simulated booking; no ticket or payment is made."""
    return create_booking(flight, passenger)


@mcp.tool
def get_simulated_booking(booking_id: str) -> dict:
    """Retrieve a simulated booking."""
    return get_booking_details(booking_id)


@mcp.tool
def cancel_simulated_booking(booking_id: str) -> dict:
    """Cancel a simulated booking; no airline booking is changed."""
    return cancel_booking(booking_id)


@mcp.tool
def simulate_confirmation(booking_id: str) -> dict:
    """Return a simulated confirmation; no email is sent."""
    return send_booking_confirmation(booking_id)

@mcp.tool()
def send_booking_confirmation_email(
    to_email: str,
    booking_id: str,
    flight_summary: str,
          ) -> str:
    """Send a simulated booking confirmation email through Gmail."""
    subject = f"Flight booking confirmation: {booking_id}"
    body = (
        f"Your simulated flight booking is confirmed.\n\n"
        f"Booking ID: {booking_id}\n"
        f"Flight: {flight_summary}\n\n"
        "This is a demo booking. No airline reservation or payment was made."
    )

    send_email(to_email, subject, body)
    return f"Confirmation email sent to {to_email}."

if __name__ == "__main__":
    mcp.run()