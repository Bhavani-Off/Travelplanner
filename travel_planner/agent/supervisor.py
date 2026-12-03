
import asyncio

from agent.base_agent import Agent, agentAsTool
from agent.flight_agent import flight_agent
from agent.hotel_agent import hotel_agent

from services.budget_service import calculate_total, check_budget


MAX_RETRIES = 2


class SupervisorAgent(Agent):

    async def run(self, request):

        request_type = request.get("request_type", "travel")

        # --------------------------------
        # 1. FLIGHT ONLY REQUEST
        # --------------------------------

        if request_type == "flight":

            print("\nSupervisor: Calling Flight Agent...")

            flight_result = await flight_agent.run(request)

            if (
                not flight_result
                or flight_result.get("status") != "success"
            ):
                return {
                    "status": "failed",
                    "request_type": "flight",
                    "failure_type": "flight_unavailable",
                    "message": "Flight not found",

                    "flight_result": flight_result or {
                        "status": "not_found",
                        "message": "No flights available for selected date"
                    },

                    "attempt_history": [
                        {
                            "attempt": 1,
                            "status": "failed",
                            "reason": "flight_unavailable"
                        }
                    ]
                }

            flight = flight_result["flight"]

            # Check available seats
            guests = request.get("guests", 1)

            if flight["available_seats"] < guests:

                return {
                    "status": "failed",
                    "request_type": "flight",
                    "failure_type": "insufficient_seats",
                    "message": "Not enough flight seats available",

                    "flight_result": {
                        "status": "insufficient_seats",
                        "available_seats": flight["available_seats"],
                        "required_seats": guests,
                        "message": (
                            f"Only {flight['available_seats']} seats "
                            f"are available, but {guests} are required."
                        )
                    },

                    "attempt_history": [
                        {
                            "attempt": 1,
                            "status": "failed",
                            "reason": "insufficient_flight_seats"
                        }
                    ]
                }

            print("\nCHEAPEST FLIGHT")
            print("-" * 45)
            print(f"Airline       : {flight['airline']}")
            print(f"Flight Price  : Rs. {flight['price']}")

            return {
                "status": "success",
                "request_type": "flight",

                "travel_details": {
                    "destination": request["destination"],
                    "travel_date": request["date"],
                    "preferred_time": request.get(
                        "preferred_time", "Any"
                    )
                },

                "flight": {
                    "airline": flight["airline"],
                    "from": flight["from"],
                    "to": flight["to"],
                    "date": flight["date"],
                    "departure_time": flight["time"],
                    "price": flight["price"],
                    "available_seats": flight["available_seats"],
                    "explanation": flight_result["explanation"]
                }
            }

        # --------------------------------
        # 2. HOTEL ONLY REQUEST
        # --------------------------------

        if request_type == "hotel":

            print("\nSupervisor: Calling Hotel Agent...")

            hotel_request = {
                "location": request["location"],
                "guests": request["guests"],
                "check_in": request["check_in"],
                "check_in_time": request["check_in_time"],
                "check_out": request["check_out"],
                "check_out_time": request["check_out_time"]
            }

            hotel_result = await hotel_agent.run(hotel_request)

            if (
                not hotel_result
                or hotel_result.get("status") != "success"
            ):
                return {
                    "status": "failed",
                    "request_type": "hotel",
                    "failure_type": "hotel_unavailable",
                    "message": "Hotel not found",

                    "hotel_result": hotel_result or {
                        "status": "not_found",
                        "message": "No hotels available for selected dates"
                    },

                    "attempt_history": [
                        {
                            "attempt": 1,
                            "status": "failed",
                            "reason": "hotel_unavailable"
                        }
                    ]
                }

            hotel = hotel_result["hotel"]

            print("\nCHEAPEST HOTEL")
            print("-" * 45)
            print(f"Hotel Name    : {hotel['name']}")
            print(f"Price/Night   : Rs. {hotel['price_per_night']}")

            return {
                "status": "success",
                "request_type": "hotel",

                "hotel": {
                    **hotel,
                    "check_in": request["check_in"],
                    "check_in_time": request["check_in_time"],
                    "check_out": request["check_out"],
                    "check_out_time": request["check_out_time"],
                    "guests": request["guests"],
                    "explanation": hotel_result["explanation"]
                }
            }

        # --------------------------------
        # 3. VALIDATE REQUEST TYPE
        # --------------------------------

        if request_type != "travel":

            return {
                "status": "failed",
                "request_type": request_type,
                "failure_type": "invalid_request",
                "message": (
                    "Invalid request type. "
                    "Use flight, hotel or travel."
                )
            }

        # --------------------------------
        # 4. PREPARE HOTEL REQUEST
        # --------------------------------

        hotel_request = {
            "location": request.get(
                "location", request.get("destination")
            ),
            "guests": request["guests"],
            "check_in": request["check_in"],
            "check_in_time": request["check_in_time"],
            "check_out": request["check_out"],
            "check_out_time": request["check_out_time"]
        }

        if not hotel_request["location"]:

            return {
                "status": "failed",
                "request_type": "travel",
                "failure_type": "invalid_request",
                "message": "Hotel location is missing",
                "attempt_history": []
            }

        best_result = None
        attempt_history = []

        # --------------------------------
        # 5. RETRY LOOP
        # --------------------------------

        for attempt in range(MAX_RETRIES + 1):

            print("\n")
            print("=" * 55)
            print(f"             ATTEMPT {attempt + 1}")
            print("=" * 55)

            # Run both agents in parallel

            print("\nSupervisor: Calling both agents...")

            flight_result, hotel_result = await asyncio.gather(
                flight_agent.run(request),
                hotel_agent.run(hotel_request)
            )

            # --------------------------------
            # 6. CHECK FLIGHT RESULT
            # --------------------------------

            flight_failed = (
                not flight_result
                or flight_result.get("status") != "success"
            )

            # --------------------------------
            # 7. CHECK HOTEL RESULT
            # --------------------------------

            hotel_failed = (
                not hotel_result
                or hotel_result.get("status") != "success"
            )

            flight = None
            hotel = None

            flight_error = None
            hotel_error = None

            # --------------------------------
            # 8. CHECK FLIGHT SEATS
            # --------------------------------

            guests = request["guests"]

            if not flight_failed:

                flight = flight_result["flight"]

                if flight["available_seats"] < guests:

                    flight_failed = True

                    flight_error = {
                        "status": "insufficient_seats",
                        "available_seats": flight["available_seats"],
                        "required_seats": guests,
                        "message": (
                            f"Only {flight['available_seats']} seats "
                            f"are available, but {guests} are required."
                        )
                    }

            else:

                flight_error = flight_result or {
                    "status": "not_found",
                    "message": "No flights available."
                }

            # --------------------------------
            # 9. PREPARE HOTEL RESULT
            # --------------------------------

            if not hotel_failed:

                hotel = hotel_result["hotel"]

            else:

                hotel_error = hotel_result or {
                    "status": "not_found",
                    "message": "No hotels available."
                }

            # --------------------------------
            # 10. RETURN BOTH AVAILABILITY RESULTS
            # --------------------------------

            if flight_failed or hotel_failed:

                attempt_history.append({
                    "attempt": attempt + 1,
                    "status": "failed",
                    "reason": (
                        "flight_and_hotel_unavailable"
                        if flight_failed and hotel_failed
                        else "insufficient_flight_seats"
                        if flight_error and flight_error.get("status") == "insufficient_seats"
                        else "flight_unavailable"
                        if flight_failed
                        else "hotel_unavailable"
                    )
                })

                # Prepare available flight details

                available_flight = None

                if not flight_failed:

                    available_flight = {
                        "airline": flight["airline"],
                        "from": flight["from"],
                        "to": flight["to"],
                        "date": flight["date"],
                        "departure_time": flight["time"],
                        "price": flight["price"],
                        "available_seats": flight["available_seats"],
                        "explanation": flight_result.get(
                            "explanation", ""
                        )
                    }

                # Prepare available hotel details

                available_hotel = None

                if not hotel_failed:

                    available_hotel = {
                        **hotel,
                        "check_in": request["check_in"],
                        "check_in_time": request["check_in_time"],
                        "check_out": request["check_out"],
                        "check_out_time": request["check_out_time"],
                        "guests": guests,
                        "explanation": hotel_result.get(
                            "explanation", ""
                        )
                    }

                # Determine failure type

                if flight_failed and hotel_failed:

                    failure_type = "flight_and_hotel_unavailable"
                    message = "Flight and hotel are unavailable."

                elif flight_failed:

                    failure_type = (
                        "insufficient_seats"
                        if flight_error.get("status") == "insufficient_seats"
                        else "flight_unavailable"
                    )

                    message = flight_error.get(
                        "message", "Flight unavailable."
                    )

                else:

                    failure_type = "hotel_unavailable"
                    message = hotel_error.get(
                        "message", "Hotel unavailable."
                    )

                return {
                    "status": "failed",
                    "request_type": "travel",
                    "failure_type": failure_type,
                    "message": message,

                    "travel_details": {
                        "destination": request["destination"],
                        "travel_date": request["date"],
                        "preferred_time": request.get(
                            "preferred_time", "Any"
                        ),
                        "guests": guests
                    },

                    "flight": available_flight,
                    "hotel": available_hotel,

                    "flight_result": flight_error,
                    "hotel_result": hotel_error,

                    "attempt_history": attempt_history
                }

            # --------------------------------
            # 11. PYTHON COST CALCULATION
            # --------------------------------

            cost_details = calculate_total(
                flight_price=flight["price"],
                hotel_price_per_night=hotel["price_per_night"],
                check_in=request["check_in"],
                check_out=request["check_out"]
            )

            budget_details = check_budget(
                total=cost_details["total"],
                budget=request["budget"]
            )

            # --------------------------------
            # 12. PRINT CHEAPEST PRICES
            # --------------------------------

            print("\nCHEAPEST AVAILABLE OPTIONS")
            print("-" * 55)

            print(f"Flight Airline        : {flight['airline']}")
            print(f"Cheapest Flight Price : Rs. {flight['price']}")

            print("\nHOTEL DETAILS")

            print(f"Hotel Name            : {hotel['name']}")

            print(
                f"Cheapest Hotel/Night  : "
                f"Rs. {hotel['price_per_night']}"
            )

            print("\nCOST CALCULATION")

            print(f"Total Nights          : {cost_details['nights']}")

            print(
                f"Hotel Total           : "
                f"Rs. {cost_details['hotel_total']}"
            )

            print(
                f"Flight Price          : "
                f"Rs. {cost_details['flight_price']}"
            )

            print("-" * 55)

            print(f"COMBINED TOTAL        : Rs. {cost_details['total']}")

            print("\nBUDGET DETAILS")

            print(f"Your Budget           : Rs. {budget_details['budget']}")

            print(
                f"Remaining Budget      : "
                f"Rs. {budget_details['remaining']}"
            )

            if budget_details["within_budget"]:

                print("Budget Status         : WITHIN BUDGET")

            else:

                print("Budget Status         : OVER BUDGET")

            print("=" * 55)

            # --------------------------------
            # 13. SAVE ATTEMPT HISTORY
            # --------------------------------

            attempt_data = {
                "attempt": attempt + 1,

                "status": (
                    "success"
                    if budget_details["within_budget"]
                    else "over_budget"
                ),

                "flight_airline": flight["airline"],
                "flight_price": flight["price"],

                "hotel_name": hotel["name"],
                "hotel_price_per_night": hotel["price_per_night"],

                "total_nights": cost_details["nights"],
                "hotel_total": cost_details["hotel_total"],

                "total_cost": cost_details["total"],

                "budget": budget_details["budget"],
                "remaining_budget": budget_details["remaining"],

                "within_budget": budget_details["within_budget"]
            }

            attempt_history.append(attempt_data)

            # --------------------------------
            # 14. PREPARE FINAL RESPONSE
            # --------------------------------

            result = {
                "status": "success",
                "request_type": "travel",
                "attempt": attempt + 1,

                "travel_details": {
                    "destination": request["destination"],
                    "travel_date": request["date"],
                    "preferred_time": request.get(
                        "preferred_time", "Any"
                    ),
                    "guests": guests
                },

                "flight": {
                    "airline": flight["airline"],
                    "from": flight["from"],
                    "to": flight["to"],
                    "date": flight["date"],
                    "departure_time": flight["time"],
                    "price": flight["price"],
                    "available_seats": flight["available_seats"],
                    "explanation": flight_result.get("explanation", "")
                },

                "hotel": {
                    "name": hotel["name"],
                    "location": hotel["location"],

                    "check_in": request["check_in"],
                    "check_in_time": request["check_in_time"],

                    "check_out": request["check_out"],
                    "check_out_time": request["check_out_time"],

                    "guests": guests,

                    "price_per_night": hotel["price_per_night"],

                    "total_nights": cost_details["nights"],

                    "total_price": cost_details["hotel_total"],

                    "explanation": hotel_result.get("explanation", "")
                },

                "cost_summary": {
                    "flight_price": cost_details["flight_price"],

                    "hotel_price_per_night": cost_details[
                        "hotel_price_per_night"
                    ],

                    "total_nights": cost_details["nights"],

                    "hotel_total": cost_details["hotel_total"],

                    "total_cost": cost_details["total"]
                },

                "budget_summary": {
                    "budget": budget_details["budget"],
                    "total_cost": budget_details["total"],
                    "remaining_budget": budget_details["remaining"],
                    "within_budget": budget_details["within_budget"]
                },

                "attempt_history": attempt_history.copy()
            }

            # --------------------------------
            # 15. STORE BEST RESULT
            # --------------------------------

            if (
                best_result is None
                or result["cost_summary"]["total_cost"]
                < best_result["cost_summary"]["total_cost"]
            ):

                best_result = result

            # --------------------------------
            # 16. CHECK BUDGET
            # --------------------------------

            if budget_details["within_budget"]:

                print("\nSUCCESS: Budget satisfied!")

                return result

            print(
                f"\nAttempt {attempt + 1}: "
                f"Budget exceeded by "
                f"Rs. {abs(budget_details['remaining'])}"
            )

            if attempt < MAX_RETRIES:

                print("\nTrying again...")

        # --------------------------------
        # 17. FINAL RESULT AFTER RETRIES
        # --------------------------------

        best_result["status"] = "over_budget"

        best_result["message"] = (
            "The cheapest available combination is above your budget."
        )

        best_result["attempt_history"] = attempt_history

        print("\nAll attempts completed.")

        print("No combination was found within the budget.")

        return best_result


# --------------------------------
# CREATE SUPERVISOR
# --------------------------------

supervisor = SupervisorAgent(

    name="Supervisor Agent",

    instructions="""
    You are the Supervisor Agent.

    Your responsibilities:

    1. Handle flight-only requests.
    2. Handle hotel-only requests.
    3. Coordinate Flight Agent and Hotel Agent.
    4. Execute both agents in parallel for combined travel.
    5. Check agent results.
    6. Calculate total cost using Python.
    7. Check the user's budget.
    8. Return structured travel results.
    9. Handle unavailable flights and hotels.
    10. Validate available flight seats against guest count.

    Never invent flight or hotel details.
    Never modify prices returned by Python tools.
    """,

    tools=[
        agentAsTool(flight_agent),
        agentAsTool(hotel_agent)
    ],

    max_steps=3
)
