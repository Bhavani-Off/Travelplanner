export interface TravelRequest {
  request_type: "flight" | "hotel" | "travel";

  destination: string;
  date: string;
  preferred_time: string;

  check_in?: string;
  check_in_time?: string;

  check_out?: string;
  check_out_time?: string;

  guests?: number;
  budget?: number;
}
export interface TravelResponse {
  flight?: any;
  hotel?: any;
  total?: number;
  status?: string;
  [key: string]: any;
}