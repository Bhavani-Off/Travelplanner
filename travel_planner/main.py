
import traceback
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent.supervisor import supervisor


app = FastAPI(
    title="Multi-Agent Travel Planner",
    description="Plan flights and hotels using Flight Agent, Hotel Agent, and Supervisor.",
    version="1.0.0"
)


# --------------------------------
# CORS CONFIGURATION
# --------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# --------------------------------
# REQUEST MODEL
# --------------------------------

class TravelRequest(BaseModel):

    request_type: Literal["flight", "hotel", "travel"] = "travel"

    destination: str
    date: str

    preferred_time: str = "Any"

    check_in: Optional[str] = None
    check_in_time: Optional[str] = None

    check_out: Optional[str] = None
    check_out_time: Optional[str] = None

    guests: Optional[int] = None

    budget: Optional[float] = None


# --------------------------------
# ROOT API
# --------------------------------

@app.get("/")
async def home():

    return {
        "message": "Multi-Agent Travel Planner API is running",
        "docs": "/docs"
    }


# --------------------------------
# PLAN TRIP API
# --------------------------------

@app.post("/plan-trip")
async def plan_trip(request: TravelRequest):

    request_data = request.model_dump(exclude_none=True)

    request_type = request.request_type

    # --------------------------------
    # VALIDATE REQUIRED FIELDS
    # --------------------------------

    required_fields = []

    if request_type == "flight":

        required_fields = [
            "destination",
            "date"
        ]

    elif request_type == "hotel":

        required_fields = [
            "destination",
            "check_in",
            "check_in_time",
            "check_out",
            "check_out_time",
            "guests"
        ]

    elif request_type == "travel":

        required_fields = [
            "destination",
            "date",
            "check_in",
            "check_in_time",
            "check_out",
            "check_out_time",
            "guests",
            "budget"
        ]

    missing_fields = [
        field
        for field in required_fields
        if request_data.get(field) is None
    ]

    if missing_fields:

        raise HTTPException(
            status_code=422,
            detail={
                "message": "Required travel details are missing.",
                "missing_fields": missing_fields
            }
        )

    # --------------------------------
    # VALIDATE NUMERIC VALUES
    # --------------------------------

    if request_type in ["hotel", "travel"]:

        if request.guests is None or request.guests <= 0:

            raise HTTPException(
                status_code=422,
                detail="Guests must be greater than zero."
            )

    if request_type == "travel":

        if request.budget is None or request.budget <= 0:

            raise HTTPException(
                status_code=422,
                detail="Budget must be greater than zero."
            )

    # --------------------------------
    # PREPARE HOTEL LOCATION
    # --------------------------------

    if request_type == "hotel":

        request_data["location"] = request.destination

    # --------------------------------
    # CALL SUPERVISOR AGENT
    # --------------------------------

    try:

        print("\n========== SUPERVISOR REQUEST ==========")
        print(request_data)

        result = await supervisor.run(request_data)

        print("\n========== SUPERVISOR RESPONSE ==========")
        print(result)

        return result

    except ValueError as error:

        print("\n========== VALIDATION ERROR ==========")
        traceback.print_exc()

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        print("\n========== TRAVEL PLANNING ERROR ==========")
        traceback.print_exc()
        print("============================================\n")

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# --------------------------------
# RUN SERVER
# --------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
