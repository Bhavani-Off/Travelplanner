from services.budget_service import (
    calculate_total,
    check_budget
)


result = calculate_total(
    flight_price=3800,
    hotel_price_per_night=1200,
    check_in="2027-01-15",
    check_out="2027-01-18"
)

budget_result = check_budget(
    total=result["total"],
    budget=10000
)

print("Cost Breakdown:", result)

print("Budget Result:", budget_result)