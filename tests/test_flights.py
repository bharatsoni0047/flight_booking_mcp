from src.flights import search_flights


def test_search_flights_returns_matching_route_and_date():
    results = search_flights("DEL", "BLR", "2026-12-20")

    assert len(results) == 5
    assert all(
        flight["origin"] == "DEL"
        and flight["destination"] == "BLR"
        and flight["date"] == "2026-12-20"
        for flight in results
    )