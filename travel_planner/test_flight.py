
import asyncio
from agent.flight_agent import flight_agent


async def main():

    request = {
        "destination": "Goa",
        "date": "2027-01-15",
        "preferred_time": "Morning"
    }

    result = await flight_agent.run(request)

    print("\nFlight Agent Result:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
