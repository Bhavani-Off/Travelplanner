
import { useState } from "react";
import type { TravelRequest } from "../../types/travel";
import { planTravel } from "../../services/travelService";
import "./TravelForm.css";

interface Props {
  onResult: (data: any) => void;
}

// Convert 24-hour time to 12-hour format
const convertTo12Hour = (time: string): string => {
  if (!time) return "";

  const [hours, minutes] = time.split(":");
  const hour = Number(hours);

  const period = hour >= 12 ? "PM" : "AM";
  const convertedHour = hour % 12 || 12;

  return `${String(convertedHour).padStart(2, "0")}:${minutes} ${period}`;
};

const TravelForm = ({ onResult }: Props) => {

  const [form, setForm] = useState<TravelRequest>({
    request_type: "travel",
    destination: "",
    date: "",
    preferred_time: "Any",
    check_in: "",
    check_in_time: "14:00",
    check_out: "",
    check_out_time: "11:00",
    guests: 1,
    budget: 10000
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target;

    setForm((prev) => ({
      ...prev,
      [name]:
        name === "guests" || name === "budget"
          ? Number(value)
          : value
    }));
  };

  const handleSubmit = async (
    e: React.FormEvent<HTMLFormElement>
  ) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    onResult(null);

    try {
      let payload: TravelRequest;

      // -----------------------------
      // FLIGHT ONLY
      // -----------------------------

      if (form.request_type === "flight") {

        payload = {
          request_type: "flight",
          destination: form.destination,
          date: form.date,
          preferred_time: form.preferred_time
        };

      }

      // -----------------------------
      // HOTEL ONLY
      // -----------------------------

      else if (form.request_type === "hotel") {

        payload = {
          request_type: "hotel",
          destination: form.destination,
          date: form.date,
          preferred_time: form.preferred_time,
          check_in: form.check_in,
          check_in_time: convertTo12Hour(
            form.check_in_time ?? "14:00"
          ),
          check_out: form.check_out,
          check_out_time: convertTo12Hour(
            form.check_out_time ?? "11:00"
          ),
          guests: Number(form.guests)
        };

      }

      // -----------------------------
      // FLIGHT + HOTEL
      // -----------------------------

      else {

        payload = {
          ...form,
          check_in_time: convertTo12Hour(
            form.check_in_time ?? "14:00"
          ),
          check_out_time: convertTo12Hour(
            form.check_out_time ?? "11:00"
          ),
          guests: Number(form.guests),
          budget: Number(form.budget)
        };

      }

      console.log("Sending API Payload:", payload);

      const result = await planTravel(payload);

      onResult(result);

    } catch (err: any) {

      console.error("Travel API Error:", err);

      const detail = err.response?.data?.detail;

      setError(
        typeof detail === "string"
          ? detail
          : detail?.message || "Unable to plan travel. Please try again."
      );

    } finally {
      setLoading(false);
    }
  };

  const isFlightOnly = form.request_type === "flight";
  const isHotelOnly = form.request_type === "hotel";
  const isTravel = form.request_type === "travel";

  return (
    <div className="travel-form-container">

      <h2>AI Travel Planner</h2>

      <p>Plan your journey with AI agents</p>

      <form onSubmit={handleSubmit}>

        {/* REQUEST TYPE */}

        <label>Request Type</label>

        <select
          name="request_type"
          value={form.request_type}
          onChange={handleChange}
        >
          <option value="travel">Flight + Hotel</option>
          <option value="flight">Flight Only</option>
          <option value="hotel">Hotel Only</option>
        </select>

        {/* DESTINATION */}

        <label>Destination</label>

        <input
          type="text"
          name="destination"
          placeholder="Enter destination"
          value={form.destination}
          onChange={handleChange}
          required
        />

        {/* TRAVEL DATE */}

        {!isHotelOnly && (
          <>
            <label>Travel Date</label>

            <input
              type="date"
              name="date"
              value={form.date}
              onChange={handleChange}
              required
            />

            <label>Preferred Time</label>

            <select
              name="preferred_time"
              value={form.preferred_time}
              onChange={handleChange}
            >
              <option value="Any">Any</option>
              <option value="Morning">Morning</option>
              <option value="Afternoon">Afternoon</option>
              <option value="Evening">Evening</option>
            </select>
          </>
        )}

        {/* HOTEL DETAILS */}

        {(isHotelOnly || isTravel) && (
          <>

            <label>Check-in Date</label>

            <input
              type="date"
              name="check_in"
              value={form.check_in}
              onChange={handleChange}
              required
            />

            <label>Check-in Time</label>

            <input
              type="time"
              name="check_in_time"
              value={form.check_in_time}
              onChange={handleChange}
              required
            />

            <label>Check-out Date</label>

            <input
              type="date"
              name="check_out"
              value={form.check_out}
              onChange={handleChange}
              required
            />

            <label>Check-out Time</label>

            <input
              type="time"
              name="check_out_time"
              value={form.check_out_time}
              onChange={handleChange}
              required
            />

            <label>Guests</label>

            <input
              type="number"
              name="guests"
              min="1"
              value={form.guests}
              onChange={handleChange}
              required
            />

          </>
        )}

        {/* BUDGET ONLY FOR COMBINED TRAVEL */}

        {isTravel && (
          <>
            <label>Budget (₹)</label>

            <input
              type="number"
              name="budget"
              min="1"
              value={form.budget}
              onChange={handleChange}
              required
            />
          </>
        )}

        {/* ERROR */}

        {error && <p className="error">{error}</p>}

        {/* SUBMIT */}

        <button type="submit" disabled={loading}>
          {loading
            ? "Planning Your Trip..."
            : isFlightOnly
            ? "Search Flights"
            : isHotelOnly
            ? "Search Hotels"
            : "Plan My Travel"}
        </button>

      </form>

    </div>
  );
};

export default TravelForm;
