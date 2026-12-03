
from agent.base_agent import Agent
from tools.hotel_tools import search_hotels


class HotelAgent(Agent):

    async def run(self, request):

        for step in range(self.max_steps):

            # 1. Search hotels using Python tool
            hotel_result = await search_hotels(
                location=request["location"],
                guests=request["guests"],
                check_in=request["check_in"],
                check_in_time=request["check_in_time"],
                check_out=request["check_out"],
                check_out_time=request["check_out_time"]
            )

            # 2. Check hotel availability
            if not hotel_result["available"]:

                return {
                    "status": "not_found",
                    "message": hotel_result["message"],
                    "hotels": []
                }

            # IMPORTANT:
            # Extract the actual hotel list from the dictionary
            hotels = hotel_result["hotels"]

            if not hotels:

                return {
                    "status": "not_found",
                    "message": "No hotels available for selected dates",
                    "hotels": []
                }

            # 3. Python selects cheapest hotel
            cheapest_hotel = min(
                hotels,
                key=lambda hotel: hotel["price_per_night"]
            )

            # 4. Ask Groq to explain the selected hotel
            prompt = f"""
            User hotel request: {request}

            Available hotels:
            {hotels}

            Selected cheapest hotel:
            {cheapest_hotel}

            Explain why this hotel is suitable.

            Do not change hotel details or prices.
            Do not invent any hotel information.
            """

            explanation = await self.ask_llm(prompt)

            # 5. Return result in Supervisor-compatible format
            return {
                "status": "success",
                "hotel": cheapest_hotel,
                "explanation": explanation,
                "message": hotel_result["message"]
            }

        return {
            "status": "failed",
            "message": "Maximum steps reached"
        }


hotel_agent = HotelAgent(
    name="Hotel Agent",

    instructions="""
    You are a Hotel Assistant.

    Your responsibilities:

    1. Explain suitable hotels.
    2. Consider hotel location.
    3. Consider guest count.
    4. Consider check-in and check-out dates.
    5. Explain why the selected hotel is suitable.

    Never invent hotel details.
    Never change prices supplied by Python.
    """,

    tools=[search_hotels],

    max_steps=3
)
