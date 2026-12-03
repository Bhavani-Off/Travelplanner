from datetime import datetime


async def search_flights(
    destination,
    date,
    preferred_time="Any"
):

    # STEP 1: Validate travel date
    try:
        travel_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).date()

    except ValueError:
        raise ValueError("Invalid travel date format")

    # STEP 2: Static flight data

    flight_data = {
         "Chennai": [
                    {
                        "airline": "IndiGo",
                        "from": "Goa",
                        "to": "Chennai",
                        "time": "09:00 AM",
                        "price": 500,
                        "available_seats": 1
                    },],

        "Goa": [
            {
                "airline": "IndiGo",
                "from": "Chennai",
                "to": "Goa",
                "time": "06:00 AM",
                "price": 4500,
                "available_seats": 6
            },
            {
                "airline": "Air India",
                "from": "Chennai",
                "to": "Goa",
                "time": "10:00 AM",
                "price": 5200,
                "available_seats": 8
            },
            {
                "airline": "SpiceJet",
                "from": "Chennai",
                "to": "Goa",
                "time": "02:00 PM",
                "price": 3800,
                "available_seats": 3
            },
            {
                "airline": "Akasa Air",
                "from": "Chennai",
                "to": "Goa",
                "time": "04:00 PM",
                "price": 3000,
                "available_seats": 3
            }
        ],

        "Delhi": [
            {
                "airline": "IndiGo",
                "from": "Chennai",
                "to": "Delhi",
                "time": "06:00 AM",
                "price": 6500,
                "available_seats": 5
            },
            {
                "airline": "Air India",
                "from": "Chennai",
                "to": "Delhi",
                "time": "10:00 AM",
                "price": 7200,
                "available_seats": 4
            },
            {
                "airline": "SpiceJet",
                "from": "Chennai",
                "to": "Delhi",
                "time": "02:00 PM",
                "price": 5800,
                "available_seats": 3
            },
            {
                "airline": "Akasa Air",
                "from": "Chennai",
                "to": "Delhi",
                "time": "04:00 PM",
                "price": 6000,
                "available_seats": 2
            }
        ],

        "Mumbai": [
            {
                "airline": "IndiGo",
                "from": "Chennai",
                "to": "Mumbai",
                "time": "06:00 AM",
                "price": 5000,
                "available_seats": 5
            },
            {
                "airline": "Air India",
                "from": "Chennai",
                "to": "Mumbai",
                "time": "10:00 AM",
                "price": 5500,
                "available_seats": 3
            },
            {
                "airline": "SpiceJet",
                "from": "Chennai",
                "to": "Mumbai",
                "time": "02:00 PM",
                "price": 4200,
                "available_seats": 4
            },
            {
                "airline": "Akasa Air",
                "from": "Chennai",
                "to": "Mumbai",
                "time": "04:00 PM",
                "price": 4800,
                "available_seats": 2
            }
        ],

        "Bangalore": [
            {
                "airline": "IndiGo",
                "from": "Chennai",
                "to": "Bangalore",
                "time": "06:00 AM",
                "price": 2500,
                "available_seats": 6
            },
            {
                "airline": "Air India",
                "from": "Chennai",
                "to": "Bangalore",
                "time": "10:00 AM",
                "price": 3000,
                "available_seats": 4
            },
            {
                "airline": "SpiceJet",
                "from": "Chennai",
                "to": "Bangalore",
                "time": "02:00 PM",
                "price": 2200,
                "available_seats": 3
            },
            {
                "airline": "Akasa Air",
                "from": "Chennai",
                "to": "Bangalore",
                "time": "04:00 PM",
                "price": 2800,
                "available_seats": 2
            }
        ]
    }

    # STEP 3: Normalize destination
    destination = destination.strip().title()

    # STEP 4: Get destination flights
    flights = flight_data.get(destination, [])

    if not flights:
        return {
            "status": "not_found",
            "message": f"No flights available for {destination}",
            "flights": []
        }

    # STEP 5: Add selected date
    flights = [
        {
            **flight,
            "date": date
        }
        for flight in flights
    ]

    # STEP 6: Filter preferred time
    if preferred_time == "Morning":

        flights = [
            flight for flight in flights
            if flight["time"] in [
                "06:00 AM",
                "10:00 AM"
            ]
        ]

    elif preferred_time == "Afternoon":

        flights = [
            flight for flight in flights
            if flight["time"] in [
                "02:00 PM",
                "04:00 PM"
            ]
        ]

    # STEP 7: Check date and seat availability
    available_flights = [
        flight for flight in flights
        if (
            flight["date"] == date
            and flight["available_seats"] > 0
        )
    ]

    # STEP 8: Return flight result
    if not available_flights:
        return {
            "status": "not_found",
            "destination": destination,
            "message": "No flights available for selected date and time",
            "flights": []
        }

    return {
        "status": "success",
        "destination": destination,
        "date": date,
        "preferred_time": preferred_time,
        "total_flights": len(available_flights),
        "flights": available_flights,
        "message": "Flights found successfully"
    }



# *******************
# from datetime import datetime


# async def search_flights(
#     destination,
#     date,
#     preferred_time="Any"
# ):

#     # STEP 1: Validate travel date
#     try:
#         travel_date = datetime.strptime(
#             date, "%Y-%m-%d"
#         ).date()

#     except ValueError:
#         raise ValueError("Invalid travel date format")

#     # STEP 2: Mock flight data
#     flights = [
#         {
#             "airline": "IndiGo",
#             "from": "Chennai",
#             "to": destination,
#             "date": date,
#             "time": "06:00 AM",
#             "price": 4500,
#             "available_seats": 6
#         },
#         {
#             "airline": "Air India",
#             "from": "Chennai",
#             "to": destination,
#             "date": date,
#             "time": "10:00 AM",
#             "price": 5200,
#             "available_seats": 0
#         },
#         {
#             "airline": "SpiceJet",
#             "from": "Chennai",
#             "to": destination,
#             "date": date,
#             "time": "02:00 PM",
#             "price": 3800,
#             "available_seats": 3
#         },
#         {
#             "airline": "Akasa Air",
#             "from": "Chennai",
#             "to": destination,
#             "date": date,
#             "time": "04:00 PM",
#             "price": 3000,
#             "available_seats": 3
#         }
#     ]

#     # STEP 3: Check preferred time
#     if preferred_time == "Morning":
#         flights = [
#             flight for flight in flights
#             if flight["time"] in [
#                 "06:00 AM", "10:00 AM"
#             ]
#         ]

#     elif preferred_time == "Afternoon":
#         flights = [
#             flight for flight in flights
#             if flight["time"] in [
#                 "02:00 PM", "04:00 PM"
#             ]
#         ]

#     # STEP 4: Check date and seat availability
#     available_flights = [
#         flight for flight in flights
#         if (
#             flight["date"] == date
#             and flight["available_seats"] > 0
#         )
#     ]

#     return available_flights
