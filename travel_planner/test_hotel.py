import asyncio
from agent.hotel_agent import hotel_agent


async def main():

    request = {
        "location": "Goa",
        "guests": 2,
        "check_in": "2027-01-15",
        "check_in_time": "02:00 PM",
        "check_out": "2027-01-18",
        "check_out_time": "11:00 AM"
    }

    result = await hotel_agent.run(request)

    print("\nHotel Agent Result:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())