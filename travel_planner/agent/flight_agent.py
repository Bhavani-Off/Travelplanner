from agent.base_agent import Agent
from tools.flight_tools import search_flights


class FlightAgent(Agent):

    async def run(self, request):

        # STEP 1: Get request details
        destination = request.get("destination")
        date = request.get("date")
        preferred_time = request.get(
            "preferred_time", "Any"
        )

        # STEP 2: Search flights
        flight_result = await search_flights(
            destination,
            date,
            preferred_time
        )

        # STEP 3: Check flight availability
        if flight_result["status"] != "success":

            return {
                "status": "not_found",
                "message": flight_result["message"],
                "flight": None
            }

        # STEP 4: Get available flights
        flights = flight_result["flights"]

        # STEP 5: Select cheapest flight
        cheapest_flight = min(
            flights,
            key=lambda flight: flight["price"]
        )

        # STEP 6: Prepare LLM prompt
        prompt = f"""
        User travel request:
        Destination: {destination}
        Date: {date}
        Preferred Time: {preferred_time}

        Available flights:
        {flights}

        Selected cheapest flight:
        {cheapest_flight}

        Explain why this flight is selected.

        Important rules:
        1. Do not change flight details.
        2. Do not invent prices.
        3. Do not invent airline names.
        4. Explain using the given flight information only.
        """

        # STEP 7: Get explanation from Groq
        explanation = await self.ask_llm(prompt)

        # STEP 8: Return selected flight
        return {
            "status": "success",
            "flight": cheapest_flight,
            "explanation": explanation,
            "message": "Cheapest flight selected successfully",
            "total_available_flights": len(flights)
        }


# STEP 9: Create Flight Agent
flight_agent = FlightAgent(
    name="Flight Agent",
    instructions="""
    You are a flight booking assistant.
    Your responsibility is to search flights
    and select the cheapest available flight.
    """,
    tools=[search_flights],
    max_steps=3
)


# 88888888888888888


# from agent.base_agent import Agent
# from tools.flight_tools import search_flights


# class FlightAgent(Agent):

#     async def run(self, request):

#         for step in range(self.max_steps):

#             # 1. Get flight details using Python tool
#             flights = await search_flights(
#                 destination=request["destination"],
#                 date=request["date"],
#                 preferred_time=request.get(
#                     "preferred_time", "Any"
#                 )
#             )

#             if not flights:
#                 return {
#                     "status": "not_found",
#                     "message": "No flights available"
#                 }

#             # 2. Python selects the cheapest flight
#             cheapest_flight = min(
#                 flights,
#                 key=lambda flight: flight["price"]
#             )

#             # 3. Send flight details to Groq
#             prompt = f"""
#             User travel request: {request}

#             Available flights:
#             {flights}

#             Selected cheapest flight:
#             {cheapest_flight}

#             Explain briefly why this flight is suitable.
#             Do not change the flight price or details.
#             """

#             explanation = await self.ask_llm(prompt)

#             # 4. Return structured result
#             return {
#                 "status": "success",
#                 "flight": cheapest_flight,
#                 "explanation": explanation
#             }

#         return {
#             "status": "failed",
#             "message": "Maximum steps reached"
#         }


# flight_agent = FlightAgent(
#     name="Flight Agent",
#     instructions="""
#     You are a Flight Assistant.

#     Your responsibilities:
#     1. Explain flight options.
#     2. Consider destination and travel date.
#     3. Consider preferred departure time.
#     4. Explain why the selected flight is suitable.

#     Never invent flight details.
#     Never change prices supplied by Python.
#     """,
#     tools=[search_flights],
#     max_steps=3
# )
