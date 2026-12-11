BOOKINGS = {}


def get_passenger_details(name, email):
    if not name.strip():
        raise ValueError("Passenger name is required.")

    if "@" not in email:
        raise ValueError("Enter a valid email address.")

    return {
        "name": name.strip(),
        "email": email.strip(),
    }


def create_booking(flight, passenger):
    booking_id = f"SIM-{len(BOOKINGS) + 1:04d}"

    booking = {
        "booking_id": booking_id,
        "status": "CONFIRMED_SIMULATED",
        "flight": flight,
        "passenger": passenger,
    }

    BOOKINGS[booking_id] = booking
    return booking


def get_booking_details(booking_id):
    booking = BOOKINGS.get(booking_id)

    if booking is None:
        raise ValueError("Simulated booking not found.")

    return booking


def cancel_booking(booking_id):
    booking = get_booking_details(booking_id)
    booking["status"] = "CANCELLED_SIMULATED"
    return booking


def send_booking_confirmation(booking_id):
    booking = get_booking_details(booking_id)

    return {
        "sent": False,
        "message": "Simulation only. No email was sent.",
        "booking_id": booking["booking_id"],
        "to": booking["passenger"]["email"],
    }