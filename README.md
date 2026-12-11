# Flight Search and Simulated Booking MCP

A beginner-friendly project that searches live flight offers, lets you choose one, creates a simulated booking, and can send a Gmail confirmation after you approve it.

> **Important:** A simulated booking does not reserve an airline seat, buy a ticket, or take payment. Flight prices and availability can change.

## The problem

A traveler wants to search flights for a route and date, compare options, save a demo booking, and optionally receive an email summary. This project shows how MCP can make functions available as tools.

## What the project does

1. Asks for the origin, destination, and travel date.
2. Searches live flight offers through the Ignav API.
3. Sorts the results by price and displays up to 10.
4. Lets the user choose a flight and confirm a simulated booking.
5. Creates a simulated booking ID.
6. Asks before sending a real Gmail confirmation.

The current client follows a fixed sequence. It is **not an AI agent yet**; no LLM chooses which tools to call.

## MCP explained simply

- **MCP server:** A program that offers tools. This project has one flight server and one booking server.
- **MCP client:** `src/mcp_client.py` connects to both servers and calls their tools.
- **MCP host:** The app that runs the client and gives the user an interface. For now, the terminal running `mcp_client.py` is the simple user interface.
- **MCP Inspector:** A separate developer tool for manually viewing and trying server tools.

The client starts the local MCP servers using **stdio transport**. MCP communication here does not use HTTP. The flight search and Gmail integrations call external HTTPS APIs from Python.

```text
User in terminal
      ↓
MCP client / simple host (src/mcp_client.py)
      ├── stdio → Flight MCP server → Ignav flight API
      └── stdio → Booking MCP server
                       ├── simulated booking logic
                       └── Gmail API, after user approval
Servers and tools
There are 2 MCP servers and 1 client program.
Flight MCP server — src/flight_mcp_server.py
- find_flights — searches flight offers by route and date.
- search_airports — searches for airports by city or airport name.
Booking MCP server — src/booking_mcp_server.py
- passenger_details — validates passenger details.
- create_simulated_booking — creates a local demo booking.
- get_simulated_booking — retrieves a demo booking.
- cancel_simulated_booking — marks a demo booking cancelled.
- simulate_confirmation — returns a demo confirmation without sending email.
- send_booking_confirmation_email — sends a real Gmail message after approval.
That is 8 tools in the current source code: 2 flight tools and 6 booking/email tools. Not every tool is called by the current client workflow.
Files and their purpose
File	Purpose
src/flights.py	Flight search logic, including sample data and Ignav API calls.
src/flight_mcp_server.py	Exposes flight functions as MCP tools.
src/bookings.py	Passenger validation and simulated booking logic.
src/booking_mcp_server.py	Exposes booking and email functions as MCP tools.
src/email_service.py	Handles Google OAuth and sends email through Gmail.
src/mcp_client.py	Asks the user questions and coordinates both MCP servers.
tests/test_flights.py	Tests sample flight search.
tests/test_bookings.py	Tests passenger validation and simulated booking behavior.
.env	Stores the Ignav API key locally.
credentials.json	Google OAuth client credentials; keep it private.
token.json	Created after Gmail authorization; keep it private.


How we designed and built it
We began with the project folder and Git setup. Then we wrote flight search logic and exposed it through an MCP server. We used MCP Inspector to explore and manually test the server. After that, we created a terminal MCP client.

Next, we added simulated booking logic in its own Python file and exposed it through a second MCP server. The same client connects to both servers. Finally, we added Gmail OAuth/email support and automated tests.

The separation is deliberate:
- The normal Python files contain the business logic.
- MCP server files expose selected functions as tools.
- The MCP client controls the current user flow and calls tools in order.
This lets another MCP-compatible host reuse the servers and tools later.
Setup
Requirements: Python 3.11 or newer, uv, and internet access for live flight search and Gmail.

From the project root in PowerShell:
uv sync
Create a .env file in the project root with your Ignav API key:
IGNAV_API_KEY=your_ignav_api_key
Keep .env private. Do not commit API keys or Google OAuth files to GitHub.

Put credentials.json in the project root. Configure the Google OAuth app, enable Gmail API, add your account as a test user, and request the gmail.send scope. After you sign in and approve access, the app creates token.json.
Run the project
From the project root:
uv run python src/mcp_client.py
Enter a route and date, select a flight from the displayed list, and confirm if you want to create a simulated booking. At the final prompt, answer y only when you want to send a real email.
Inspect the MCP servers
Inspect the flight server:
uv run fastmcp dev inspector src/flight_mcp_server.py
Inspect the booking server in another terminal:
uv run fastmcp dev inspector src/booking_mcp_server.py
MCP Inspector is mainly for development and manual testing. The project’s normal workflow runs through mcp_client.py.
Run the tests
uv run python -m pytest
The current test suite has 7 tests: 1 flight search test and 6 booking/passenger/confirmation tests. The successful run during development reported 7 passed. These tests do not call Ignav or send Gmail messages.
Challenges we faced
- Learning Git staging, commits, pushes, and branches.
- Installing Node.js for MCP Inspector and refreshing the terminal PATH.
- Fixing server filenames and paths so the client could launch both MCP servers.
- Setting up an external flight API key and Google OAuth test users.
- Understanding that a simulated booking is not a real airline reservation.
- Keeping real email sending behind a separate confirmation prompt.
- Fixing pytest imports by running tests with uv run python -m pytest from the project root.
Current limitations
- Simulated bookings are stored in memory and disappear when the booking server stops.
- The client uses terminal prompts and a fixed workflow.
- The project is not agentic yet; it has no LLM deciding which tools to call.
- The flight API results are offers, not guaranteed seats or final booking prices.
- Email sending is real, so users must approve it carefully.
What could be better later
- Store simulated bookings in SQLite so they persist after restart.
- Add input validation and clearer errors for invalid dates, airport codes, and API failures.
- Add tests for MCP server tools and email formatting using mocks, without sending real messages.
- Add logging and a GitHub Actions workflow to run tests automatically.
- Add a web interface. FastAPI could serve the web UI and HTTP endpoints, while MCP servers remain the tool layer.
- Add an AI agent later to understand requests such as “find a flight under ₹15,000 and email me the options,” choose tools, and ask before sending an email.
- Add a mock or cached flight-search mode to reduce external API requests during development.
Safety and privacy
This project can send a real email after you approve it. It does not book or pay for airline tickets. Never commit .env, credentials.json, or token.json to GitHub.