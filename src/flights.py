FLIGHTS = [
    {"airline": "IndiGo", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "09:15", "arrival": "11:20", "price_inr": 5200},
    {"airline": "Air India", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "13:40", "arrival": "15:50", "price_inr": 6100},
    {"airline": "Akasa Air", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "06:20", "arrival": "08:35", "price_inr": 4800},
    {"airline": "SpiceJet", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "17:10", "arrival": "19:25", "price_inr": 5700},
    {"airline": "Vistara", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "20:30", "arrival": "22:40", "price_inr": 7200},
    {"airline": "IndiGo", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "11:00", "arrival": "13:10", "price_inr": 4950},
    {"airline": "Air India", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "07:45", "arrival": "10:00", "price_inr": 6500},
    {"airline": "Akasa Air", "origin": "DEL", "destination": "BOM", "date": "2026-12-20", "departure": "15:25", "arrival": "17:40", "price_inr": 5300},

    {"airline": "IndiGo", "origin": "DEL", "destination": "BLR", "date": "2026-12-20", "departure": "08:00", "arrival": "10:45", "price_inr": 5700},
    {"airline": "Air India", "origin": "DEL", "destination": "BLR", "date": "2026-12-20", "departure": "12:30", "arrival": "15:15", "price_inr": 6900},
    {"airline": "Akasa Air", "origin": "DEL", "destination": "BLR", "date": "2026-12-20", "departure": "16:00", "arrival": "18:50", "price_inr": 5400},
    {"airline": "SpiceJet", "origin": "DEL", "destination": "BLR", "date": "2026-12-20", "departure": "19:20", "arrival": "22:10", "price_inr": 6200},
    {"airline": "IndiGo", "origin": "DEL", "destination": "BLR", "date": "2026-12-20", "departure": "06:15", "arrival": "09:00", "price_inr": 5900},

    {"airline": "IndiGo", "origin": "BOM", "destination": "DEL", "date": "2026-12-20", "departure": "09:00", "arrival": "11:10", "price_inr": 5100},
    {"airline": "Air India", "origin": "BOM", "destination": "DEL", "date": "2026-12-20", "departure": "14:15", "arrival": "16:30", "price_inr": 6400},
    {"airline": "Akasa Air", "origin": "BOM", "destination": "DEL", "date": "2026-12-20", "departure": "18:40", "arrival": "20:50", "price_inr": 4700},

    {"airline": "IndiGo", "origin": "DEL", "destination": "BOM", "date": "2026-12-21", "departure": "07:10", "arrival": "09:20", "price_inr": 5000},
    {"airline": "Air India", "origin": "DEL", "destination": "BOM", "date": "2026-12-21", "departure": "10:45", "arrival": "13:00", "price_inr": 6300},
    {"airline": "Akasa Air", "origin": "DEL", "destination": "BOM", "date": "2026-12-21", "departure": "15:30", "arrival": "17:40", "price_inr": 4600},
    {"airline": "SpiceJet", "origin": "DEL", "destination": "BOM", "date": "2026-12-21", "departure": "21:00", "arrival": "23:15", "price_inr": 5500},
]


def search_flights(origin, destination, travel_date):
    origin = origin.strip().upper()
    destination = destination.strip().upper()

    matching_flights = []

    for flight in FLIGHTS:
        if (
            flight["origin"] == origin
            and flight["destination"] == destination
            and flight["date"] == travel_date
        ):
            matching_flights.append(flight)

    matching_flights.sort(key=lambda flight: flight["price_inr"])

    return matching_flights


import os

import requests
from dotenv import load_dotenv


load_dotenv()


def search_live_flights(origin, destination, travel_date):
    api_key = os.getenv("IGNAV_API_KEY")

    if not api_key:
        raise ValueError("IGNAV_API_KEY is missing from the .env file.")

    response = requests.post(
        "https://ignav.com/api/fares/one-way",
        headers={"X-Api-Key": api_key},
        json={
            "origin": origin.strip().upper(),
            "destination": destination.strip().upper(),
            "departure_date": travel_date,
            "market": "IN",
        },
        timeout=30,
    )

    response.raise_for_status()
    data = response.json()

    flights = []

    for itinerary in data.get("itineraries", []):
        outbound = itinerary.get("outbound", {})
        segments = outbound.get("segments", [])

        if not segments:
            continue

        flights.append(
            {
                "airline": outbound.get("carrier", "Unknown airline"),
                "departure": segments[0]["departure_time_local"].split("T")[1][:5],
                "arrival": segments[-1]["arrival_time_local"].split("T")[1][:5],
                "price": itinerary["price"]["amount"],
                "currency": itinerary["price"]["currency"],
                "duration_minutes": outbound.get("duration_minutes"),
                "stops": len(segments) - 1,
                "ignav_id": itinerary["ignav_id"],
            }
        )

    return flights


def search_airports(query):
    api_key = os.getenv("IGNAV_API_KEY")

    if not api_key:
        raise ValueError("IGNAV_API_KEY is missing from the .env file.")

    response = requests.get(
        "https://ignav.com/api/airports",
        headers={"X-Api-Key": api_key},
        params={"q": query, "limit": 5},
        timeout=30,
    )

    response.raise_for_status()
    return response.json()