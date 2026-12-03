
import "./TravelResult.css";

interface Props {
  result: any;
}

const formatCurrency = (amount: number | string | undefined) => {
  const value = Number(amount ?? 0);

  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0
  }).format(value);
};

const formatDate = (date: string) => {
  if (!date) return "-";

  const [year, month, day] = date.split("-");

  return new Date(
    Number(year),
    Number(month) - 1,
    Number(day)
  ).toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric"
  });
};

const TravelResult = ({ result }: Props) => {

  if (!result) return null;

  const flight = result.flight;
  const hotel = result.hotel;

  const costs = result.cost_summary;
  const budget = result.budget_summary;
  const details = result.travel_details;

  const hasFlight = Boolean(flight);
  const hasHotel = Boolean(hotel);

  // --------------------------------
  // FLIGHT AVAILABILITY
  // --------------------------------

  const flightUnavailable = Boolean(result.flight_result);

  const hotelUnavailable = Boolean(result.hotel_result);

  const insufficientSeats =
    result.flight_result?.status === "insufficient_seats";

  // --------------------------------
  // HOTEL NIGHTS
  // --------------------------------

  const calculateNights = () => {

    if (!hotel?.check_in || !hotel?.check_out) return 0;

    const checkIn = new Date(`${hotel.check_in}T00:00:00`);
    const checkOut = new Date(`${hotel.check_out}T00:00:00`);

    const difference = checkOut.getTime() - checkIn.getTime();

    return Math.max(
      0,
      Math.round(difference / (1000 * 60 * 60 * 24))
    );
  };

  const totalNights =
    Number(costs?.total_nights) > 0
      ? Number(costs.total_nights)
      : Number(hotel?.total_nights) > 0
        ? Number(hotel.total_nights)
        : calculateNights();

  const hotelPricePerNight = Number(
    hotel?.price_per_night ?? costs?.hotel_price_per_night ?? 0
  );

  const hotelTotal =
    Number(hotel?.total_price) > 0
      ? Number(hotel.total_price)
      : Number(costs?.hotel_total) > 0
        ? Number(costs.hotel_total)
        : hotelPricePerNight * totalNights;

  // --------------------------------
  // FAILURE MESSAGE
  // --------------------------------

  const flightErrorMessage =
    result.flight_result?.message ||
    result.message ||
    "No flights available.";

  const hotelErrorMessage =
    result.hotel_result?.message ||
    result.message ||
    "No hotels available.";

  const isFailed = result.status === "failed";

  return (

    <div className="travel-result">

      {/* HEADER */}

      <div className="result-header">

        <div>
          <span className="result-label">YOUR TRAVEL PLAN</span>

          <h2>
            Your Trip to {details?.destination || "-"}
          </h2>

          <p>
            Your AI travel planner has prepared your itinerary.
          </p>
        </div>

        <span
          className={`status-badge ${
            result.status === "success"
              ? "success"
              : result.status === "over_budget"
                ? "warning"
                : "warning"
          }`}
        >
          {result.status === "success"
            ? "Plan Ready"
            : result.status === "over_budget"
              ? "Budget Exceeded"
              : "Availability Issue"}
        </span>

      </div>

      {/* TRIP OVERVIEW */}

      {result.request_type !== "hotel" && details && (

        <div className="overview-card">

          <h3>Trip Overview</h3>

          <div className="overview-grid">

            <div className="overview-item">
              <span>Destination</span>
              <strong>{details.destination || "-"}</strong>
            </div>

            <div className="overview-item">
              <span>Travel Date</span>
              <strong>{formatDate(details.travel_date)}</strong>
            </div>

            <div className="overview-item">
              <span>Travellers</span>
              <strong>{details.guests || "-"} Guests</strong>
            </div>

            <div className="overview-item">
              <span>Preferred Time</span>
              <strong>{details.preferred_time || "Any"}</strong>
            </div>

          </div>

        </div>
      )}

      {/* --------------------------------
          FLIGHT CARD
      -------------------------------- */}

      {(hasFlight || flightUnavailable) && (

        <div className="result-card">

          <div className="section-heading">

            <div className="section-icon">✈️</div>

            <div>
              <h3>Your Flight</h3>
              <p>Flight journey details</p>
            </div>

          </div>

          {flightUnavailable ? (

            <div className="hotel-unavailable">

              <h2>
                {insufficientSeats
                  ? "Insufficient Flight Seats"
                  : "Flight Not Available"}
              </h2>

              <p>{flightErrorMessage}</p>

              {insufficientSeats && (

                <div className="detail-grid">

                  <div>
                    <span>Available Seats</span>
                    <strong>
                      {result.flight_result.available_seats}
                    </strong>
                  </div>

                  <div>
                    <span>Required Seats</span>
                    <strong>
                      {result.flight_result.required_seats}
                    </strong>
                  </div>

                </div>

              )}

              <span>
                Please try another travel date or destination.
              </span>

            </div>

          ) : (

            <>

              <div className="flight-route">

                <div className="route-location">
                  <span>FROM</span>
                  <h2>{flight.from}</h2>
                  <p>{flight.departure_time}</p>
                </div>

                <div className="route-line">
                  <span>✈</span>
                  <div></div>
                </div>

                <div className="route-location">
                  <span>TO</span>
                  <h2>{flight.to}</h2>
                  <p>{formatDate(flight.date)}</p>
                </div>

              </div>

              <div className="detail-grid">

                <div>
                  <span>Airline</span>
                  <strong>{flight.airline}</strong>
                </div>

                <div>
                  <span>Departure Date</span>
                  <strong>{formatDate(flight.date)}</strong>
                </div>

                <div>
                  <span>Departure Time</span>
                  <strong>{flight.departure_time}</strong>
                </div>

                <div>
                  <span>Available Seats</span>
                  <strong>{flight.available_seats}</strong>
                </div>

              </div>

              <div className="price-row">
                <span>Flight Price</span>
                <strong>{formatCurrency(flight.price)}</strong>
              </div>

            </>

          )}

        </div>

      )}

      {/* --------------------------------
          HOTEL CARD
      -------------------------------- */}

      {(hasHotel || hotelUnavailable) && (

        <div className="result-card">

          <div className="section-heading">

            <div className="section-icon">🏨</div>

            <div>
              <h3>Your Hotel</h3>
              <p>Accommodation details</p>
            </div>

          </div>

          {hotelUnavailable ? (

            <div className="hotel-unavailable">

              <h2>Hotel Not Available</h2>

              <p>{hotelErrorMessage}</p>

              <span>
                Please try another location or change your dates.
              </span>

            </div>

          ) : (

            <>

              <div className="hotel-heading">

                <div>
                  <h2>{hotel.name}</h2>
                  <p>📍 {hotel.location}</p>
                </div>

                <span className="hotel-tag">
                  Selected Hotel
                </span>

              </div>

              <div className="hotel-dates">

                <div>
                  <span>CHECK-IN</span>
                  <h3>{formatDate(hotel.check_in)}</h3>
                  <p>{hotel.check_in_time}</p>
                </div>

                <div className="stay-duration">
                  <span>{totalNights} Nights</span>
                  <div></div>
                </div>

                <div>
                  <span>CHECK-OUT</span>
                  <h3>{formatDate(hotel.check_out)}</h3>
                  <p>{hotel.check_out_time}</p>
                </div>

              </div>

              <div className="detail-grid">

                <div>
                  <span>Guests</span>
                  <strong>{hotel.guests}</strong>
                </div>

                <div>
                  <span>Price Per Night</span>
                  <strong>
                    {formatCurrency(hotelPricePerNight)}
                  </strong>
                </div>

              </div>

              <div className="price-row">

                <span>
                  Hotel Total ({totalNights} Nights)
                </span>

                <strong>{formatCurrency(hotelTotal)}</strong>

              </div>

            </>

          )}

        </div>

      )}

      {/* --------------------------------
          COST SUMMARY
      -------------------------------- */}

      {costs && (

        <div className="cost-card">

          <h3>Trip Cost Breakdown</h3>

          <div className="cost-row">
            <span>Flight Cost</span>
            <strong>
              {formatCurrency(costs.flight_price)}
            </strong>
          </div>

          <div className="cost-row">
            <span>Hotel ({totalNights} Nights)</span>
            <strong>{formatCurrency(hotelTotal)}</strong>
          </div>

          <div className="cost-divider"></div>

          <div className="total-row">
            <span>Total Trip Cost</span>
            <strong>
              {formatCurrency(costs.total_cost)}
            </strong>
          </div>

        </div>

      )}

      {/* --------------------------------
          BUDGET SUMMARY
      -------------------------------- */}

      {budget && (

        <div className="budget-card">

          <h3>Your Budget Summary</h3>

          <div className="budget-row">
            <span>Your Budget</span>
            <strong>{formatCurrency(budget.budget)}</strong>
          </div>

          <div className="budget-row">
            <span>Total Trip Cost</span>
            <strong>{formatCurrency(budget.total_cost)}</strong>
          </div>

          <div className="budget-divider"></div>

          <div className="remaining-budget">

            <div>
              <span>Remaining Budget</span>
              <h2>
                {formatCurrency(budget.remaining_budget)}
              </h2>
            </div>

            <span
              className={`budget-status ${
                budget.within_budget ? "within" : "exceeded"
              }`}
            >
              {budget.within_budget
                ? "Within Budget"
                : "Budget Exceeded"}
            </span>

          </div>

        </div>

      )}

      {/* --------------------------------
          ATTEMPT HISTORY
      -------------------------------- */}

      {result.attempt_history?.length > 0 && (

        <div className="cost-card">

          <h3>
            {isFailed
              ? "Availability Check History"
              : "Budget Optimization Attempts"}
          </h3>

          {result.attempt_history.map((item: any) => (

            <div
              key={item.attempt}
              className="cost-row"
            >

              <span>
                Attempt {item.attempt} - {item.status}
              </span>

              <strong>
                {item.total_cost !== undefined
                  ? formatCurrency(item.total_cost)
                  : item.reason || "-"}
              </strong>

            </div>

          ))}

        </div>

      )}

      {/* --------------------------------
          ATTEMPT INFO
      -------------------------------- */}

      {result.attempt && (

        <p className="attempt-info">
          Travel plan generated in attempt {result.attempt}
        </p>

      )}

    </div>

  );
};

export default TravelResult;
