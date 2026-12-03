import axios from "axios";
import type { TravelRequest } from "../types/travel";

const API_URL = "http://127.0.0.1:8000";

export const planTravel = async (data: TravelRequest) => {
  try {
    const response = await axios.post(
      `${API_URL}/plan-trip`,
      data
    );

    return response.data;

  } catch (error) {
    console.error("Travel API Error:", error);
    throw error;
  }
};