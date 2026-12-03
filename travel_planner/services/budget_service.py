from datetime import datetime


def calculate_nights(check_in, check_out):

    start = datetime.strptime(check_in, "%Y-%m-%d")
    end = datetime.strptime(check_out, "%Y-%m-%d")

    nights = (end - start).days

    if nights <= 0:
        raise ValueError("Check-out must be after check-in")

    return nights


def calculate_total(
    flight_price,
    hotel_price_per_night,
    check_in,
    check_out
):

    nights = calculate_nights(check_in, check_out)

    hotel_total = hotel_price_per_night * nights

    total = flight_price + hotel_total

    return {
        "flight_price": flight_price,
        "hotel_price_per_night": hotel_price_per_night,
        "nights": nights,
        "hotel_total": hotel_total,
        "total": total
    }


def check_budget(total, budget):

    return {
        "total": total,
        "budget": budget,
        "remaining": budget - total,
        "within_budget": total <= budget
    }