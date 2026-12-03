
from datetime import datetime


async def search_hotels(
    location,
    guests,
    check_in,
    check_in_time,
    check_out,
    check_out_time
):

    # STEP 1: Validate date and time
    try:
        check_in_datetime = datetime.strptime(
            f"{check_in} {check_in_time}",
            "%Y-%m-%d %I:%M %p"
        )

        check_out_datetime = datetime.strptime(
            f"{check_out} {check_out_time}",
            "%Y-%m-%d %I:%M %p"
        )

    except (ValueError, TypeError):
        raise ValueError("Invalid date or time format")

    # STEP 2: Validate check-in and check-out
    if check_out_datetime <= check_in_datetime:
        raise ValueError(
            "Check-out must be after check-in"
        )

    if guests <= 0:
        raise ValueError(
            "Guests must be greater than zero"
        )

    # STEP 3: Mock hotel data
    # All hotels are available for any selected dates.

    hotels = [
   # GOA
    {
        "name": "Economy Guest House",
        "location": "Goa",
        "price_per_night": 800,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Budget Stay",
        "location": "Goa",
        "price_per_night": 1200,
        "max_guests": 3,
        "booked_dates": []
    },
    {
        "name": "Goa Beach Resort",
        "location": "Goa",
        "price_per_night": 2500,
        "max_guests": 4,
        "booked_dates": []
    },

    # MUMBAI
    {
        "name": "Mumbai Comfort Stay",
        "location": "Mumbai",
        "price_per_night": 1500,
        "max_guests": 3,
        "booked_dates": []
    },
    {
        "name": "Mumbai Grand Hotel",
        "location": "Mumbai",
        "price_per_night": 2500,
        "max_guests": 4,
        "booked_dates": []
    },
    {
        "name": "Marine Drive Luxury Hotel",
        "location": "Mumbai",
        "price_per_night": 4500,
        "max_guests": 5,
        "booked_dates": []
    },

    # CHENNAI
    {
        "name": "Chennai Budget Hotel",
        "location": "Chennai",
        "price_per_night": 1000,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Chennai Comfort Hotel",
        "location": "Chennai",
        "price_per_night": 2000,
        "max_guests": 4,
        "booked_dates": []
    },
    {
        "name": "Marina Premium Stay",
        "location": "Chennai",
        "price_per_night": 3500,
        "max_guests": 5,
        "booked_dates": []
    },

    # DELHI
    {
        "name": "Delhi Budget Hotel",
        "location": "Delhi",
        "price_per_night": 1200,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Delhi Comfort Stay",
        "location": "Delhi",
        "price_per_night": 2000,
        "max_guests": 4,
        "booked_dates": []
    },
    {
        "name": "Delhi Premium Hotel",
        "location": "Delhi",
        "price_per_night": 3500,
        "max_guests": 5,
        "booked_dates": []
    },

    # BANGALORE
    {
        "name": "Bangalore Budget Inn",
        "location": "Bangalore",
        "price_per_night": 1000,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Bangalore Business Hotel",
        "location": "Bangalore",
        "price_per_night": 2200,
        "max_guests": 4,
        "booked_dates": []
    },
    {
        "name": "Bangalore Luxury Suites",
        "location": "Bangalore",
        "price_per_night": 4000,
        "max_guests": 5,
        "booked_dates": []
    },

    # HYDERABAD
    {
        "name": "Hyderabad Budget Stay",
        "location": "Hyderabad",
        "price_per_night": 900,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Hyderabad Comfort Hotel",
        "location": "Hyderabad",
        "price_per_night": 1800,
        "max_guests": 4,
        "booked_dates": []
    },
    {
        "name": "Hyderabad Royal Suites",
        "location": "Hyderabad",
        "price_per_night": 3200,
        "max_guests": 5,
        "booked_dates": []
    },

    # KERALA
    {
        "name": "Kochi Budget Rooms",
        "location": "Kochi",
        "price_per_night": 1000,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Kochi Backwater Resort",
        "location": "Kochi",
        "price_per_night": 2800,
        "max_guests": 4,
        "booked_dates": []
    },

    # JAIPUR
    {
        "name": "Jaipur Heritage Stay",
        "location": "Jaipur",
        "price_per_night": 1500,
        "max_guests": 3,
        "booked_dates": []
    },
    {
        "name": "Jaipur Royal Palace Hotel",
        "location": "Jaipur",
        "price_per_night": 4000,
        "max_guests": 5,
        "booked_dates": []
    },

    # OOTY
    {
        "name": "Ooty Hill View Stay",
        "location": "Ooty",
        "price_per_night": 1800,
        "max_guests": 3,
        "booked_dates": []
    },
    {
        "name": "Ooty Mountain Resort",
        "location": "Ooty",
        "price_per_night": 3000,
        "max_guests": 4,
        "booked_dates": []
    },

    # MYSORE
    {
        "name": "Mysore Budget Lodge",
        "location": "Mysore",
        "price_per_night": 900,
        "max_guests": 2,
        "booked_dates": []
    },
    {
        "name": "Mysore Palace View Hotel",
        "location": "Mysore",
        "price_per_night": 2500,
        "max_guests": 4,
        "booked_dates": []
    }
]

    
    # STEP 4: Filter hotels by location and guest capacity
    available_hotels = []

    for hotel in hotels:

        # Check location
        if hotel["location"].lower() != location.strip().lower():
            continue

        # Check guest capacity
        if hotel["max_guests"] < guests:
            continue

        # No booked dates: available for all selected dates
        available_hotels.append(hotel)

    # STEP 5: Return unavailable response
    if not available_hotels:
        return {
            "status": "not_found",
            "available": False,
            "message": (
                f"No hotels available in {location} "
                f"for {guests} guests."
            ),
            "total_hotels": 0,
            "hotels": []
        }

    # STEP 6: Calculate number of nights
    total_nights = (
        check_out_datetime.date() -
        check_in_datetime.date()
    ).days

    # STEP 7: Calculate hotel prices
    for hotel in available_hotels:
        hotel["total_nights"] = total_nights
        hotel["total_price"] = (
            hotel["price_per_night"] * total_nights
        )

    # STEP 8: Return successful response
    return {
        "status": "success",
        "available": True,
        "message": (
            f"{len(available_hotels)} hotels available "
            f"in {location}."
        ),
        "total_hotels": len(available_hotels),
        "check_in": check_in,
        "check_out": check_out,
        "guests": guests,
        "total_nights": total_nights,
        "hotels": available_hotels
    }
