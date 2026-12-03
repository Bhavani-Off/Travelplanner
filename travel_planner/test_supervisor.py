
import asyncio

from agent.supervisor import supervisor


def display_result(result):

    print("\n")
    print("=" * 65)
    print("                  TRAVEL PLANNER REPORT")
    print("=" * 65)

    # --------------------------------
    # 1. STATUS
    # --------------------------------

    status = result.get("status", "unknown").upper()

    print(f"\nTRIP STATUS: {status}")
    print("-" * 65)

    if result.get("message"):
        print(f"\nMessage: {result['message']}")

    # --------------------------------
    # 2. TRAVEL DETAILS
    # --------------------------------

    travel = result.get("travel_details")

    if travel:
        print("\n[1] TRAVEL DETAILS")
        print("-" * 65)

        print(f"Destination       : {travel.get('destination', 'N/A')}")
        print(f"Travel Date       : {travel.get('travel_date', 'N/A')}")
        print(f"Preferred Time    : {travel.get('preferred_time', 'N/A')}")
        
        if travel.get("guests") is not None:
            print(f"Guests            : {travel['guests']}")

    # --------------------------------
    # 3. FLIGHT DETAILS
    # --------------------------------

    flight = result.get("flight")

    if flight:
        print("\n[2] FLIGHT DETAILS")
        print("-" * 65)

        print(f"Airline           : {flight.get('airline', 'N/A')}")
        print(f"From              : {flight.get('from', 'N/A')}")
        print(f"To                : {flight.get('to', 'N/A')}")
        print(f"Date              : {flight.get('date', 'N/A')}")
        print(f"Departure Time    : {flight.get('departure_time', 'N/A')}")
        print(f"Available Seats   : {flight.get('available_seats', 'N/A')}")
        print(f"Flight Price      : Rs. {flight.get('price', 'N/A')}")

        print("\nFlight Explanation:")
        print("-" * 65)
        print(flight.get("explanation", "No explanation available"))

    # --------------------------------
    # 4. HOTEL DETAILS
    # --------------------------------

    hotel = result.get("hotel")

    if hotel:
        print("\n[3] HOTEL DETAILS")
        print("-" * 65)

        print(f"Hotel Name        : {hotel.get('name', 'N/A')}")
        print(f"Location          : {hotel.get('location', 'N/A')}")
        print(
            f"Check-in          : {hotel.get('check_in', 'N/A')} "
            f"{hotel.get('check_in_time', '')}"
        )
        print(
            f"Check-out         : {hotel.get('check_out', 'N/A')} "
            f"{hotel.get('check_out_time', '')}"
        )
        print(f"Guests            : {hotel.get('guests', 'N/A')}")
        print(
            f"Price Per Night   : "
            f"Rs. {hotel.get('price_per_night', 'N/A')}"
        )

        print("\nHotel Explanation:")
        print("-" * 65)
        print(hotel.get("explanation", "No explanation available"))

    # --------------------------------
    # 5. COST SUMMARY
    # --------------------------------

    cost = result.get("cost_summary")

    if cost:
        print("\n[4] COST SUMMARY")
        print("-" * 65)

        print(f"Flight Price      : Rs. {cost['flight_price']}")
        print(f"Hotel Per Night   : Rs. {cost['hotel_price_per_night']}")
        print(f"Total Nights      : {cost['total_nights']}")
        print(f"Hotel Total       : Rs. {cost['hotel_total']}")

        print("-" * 65)
        print(f"TOTAL COST        : Rs. {cost['total_cost']}")

    # --------------------------------
    # 6. BUDGET SUMMARY
    # --------------------------------

    budget = result.get("budget_summary")

    if budget:
        print("\n[5] BUDGET SUMMARY")
        print("-" * 65)

        print(f"Your Budget       : Rs. {budget['budget']}")
        print(f"Total Cost        : Rs. {budget['total_cost']}")
        print(f"Remaining Budget  : Rs. {budget['remaining_budget']}")

        if budget["within_budget"]:
            print("\nRESULT: Your trip is within budget!")
        else:
            print(
                f"\nRESULT: Budget exceeded by "
                f"Rs. {abs(budget['remaining_budget'])}"
            )

    # --------------------------------
    # 7. ATTEMPT PRICE COMPARISON
    # --------------------------------

    history = result.get("attempt_history", [])

    if history:

        print("\n[6] ATTEMPT PRICE COMPARISON")
        print("-" * 65)

        for item in history:

            print(f"\nAttempt             : {item['attempt']}")

            print(f"Flight Airline      : {item['flight_airline']}")
            print(f"Flight Price        : Rs. {item['flight_price']}")

            print(f"Hotel Name          : {item['hotel_name']}")
            print(
                f"Hotel Price/Night   : "
                f"Rs. {item['hotel_price_per_night']}"
            )

            print(f"Total Nights        : {item['total_nights']}")
            print(f"Hotel Total         : Rs. {item['hotel_total']}")

            print(f"Combined Total      : Rs. {item['total_cost']}")
            print(f"Your Budget         : Rs. {item['budget']}")
            print(
                f"Remaining Budget    : "
                f"Rs. {item['remaining_budget']}"
            )

            if item["within_budget"]:
                print("Budget Status       : WITHIN BUDGET")
            else:
                print("Budget Status       : OVER BUDGET")

            print("-" * 65)

    # --------------------------------
    # 8. FINAL REPORT
    # --------------------------------

    print("\n" + "=" * 65)
    print("                     END OF REPORT")
    print("=" * 65)


# --------------------------------
# MAIN FUNCTION
# --------------------------------

async def main():

    request = {
        "request_type": "travel",
        "destination": "Goa",
        "date": "2027-01-15",
        "preferred_time": "Morning",
        "check_in": "2027-01-15",
        "check_in_time": "02:00 PM",
        "check_out": "2027-01-18",
        "check_out_time": "11:00 AM",
        "guests": 2,
        "budget": 10000
    }

    print("\nStarting Travel Planner...")

    result = await supervisor.run(request)

    display_result(result)


# --------------------------------
# RUN PROGRAM
# --------------------------------

if __name__ == "__main__":
    asyncio.run(main())
