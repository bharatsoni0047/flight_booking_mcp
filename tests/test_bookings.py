import pytest

from src import bookings


@pytest.fixture(autouse=True)
def clear_bookings():
    bookings.BOOKINGS.clear()


def test_passenger_details_trims_whitespace():
    passenger = bookings.get_passenger_details("  Bharat  ", " bharat@example.com ")

    assert passenger == {
        "name": "Bharat",
        "email": "bharat@example.com",
    }


def test_passenger_details_rejects_blank_name():
    with pytest.raises(ValueError, match="Passenger name is required"):
        bookings.get_passenger_details("   ", "bharat@example.com")


def test_create_and_get_simulated_booking():
    flight = {"airline": "IndiGo", "price": 5000}
    passenger = {"name": "Bharat", "email": "bharat@example.com"}

    booking = bookings.create_booking(flight, passenger)

    assert booking["booking_id"] == "SIM-0001"
    assert booking["status"] == "CONFIRMED_SIMULATED"
    assert bookings.get_booking_details("SIM-0001") == booking


def test_cancel_simulated_booking():
    booking = bookings.create_booking(
        {"airline": "IndiGo"},
        {"name": "Bharat", "email": "bharat@example.com"},
    )

    cancelled = bookings.cancel_booking(booking["booking_id"])

    assert cancelled["status"] == "CANCELLED_SIMULATED"


def test_unknown_booking_raises_error():
    with pytest.raises(ValueError, match="Simulated booking not found"):
        bookings.get_booking_details("SIM-9999")


def test_confirmation_is_simulated_only():
    booking = bookings.create_booking(
        {"airline": "IndiGo"},
        {"name": "Bharat", "email": "bharat@example.com"},
    )

    result = bookings.send_booking_confirmation(booking["booking_id"])

    assert result["sent"] is False
    assert result["to"] == "bharat@example.com"
    assert "No email was sent" in result["message"]