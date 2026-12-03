# AI Travel Planner - Flight and Hotel Agent System

## 1. Project Overview

The AI Travel Planner is a multi-agent application that helps users plan their travel by searching for flights and hotels.

The system uses a Supervisor Agent to coordinate the Flight Agent and Hotel Agent. It processes user requests, checks flight and hotel availability, and returns the final travel plan.

If a flight or hotel is unavailable, the system identifies the failure and returns an appropriate response.

## 2. Project Objectives

- Automate flight and hotel search.
- Coordinate multiple AI agents using a Supervisor Agent.
- Validate user travel details.
- Check flight and hotel availability.
- Handle unavailable flights and hotels.
- Return structured JSON responses to the frontend.

## 3. Technology Stack

### Frontend
- React
- TypeScript
- Vite
- Axios
- HTML and CSS

### Backend
- Python
- FastAPI
- Uvicorn
- Asyncio
- Groq API

## 4. Project Architecture

The project contains the following agents:

### Supervisor Agent
The Supervisor Agent is the main coordinator.

Responsibilities:
- Receive the travel request.
- Call the Flight Agent and Hotel Agent.
- Collect their responses.
- Check the availability of both services.
- Coordinate retry attempts.
- Return the final result.

### Flight Agent
The Flight Agent searches for available flights.

Responsibilities:
- Validate the travel date.
- Check the destination and preferred time.
- Search flight information.
- Return available flight details.
- Report flight unavailability.

### Hotel Agent
The Hotel Agent searches for available hotels.

Responsibilities:
- Validate hotel check-in and check-out dates.
- Check the destination and budget.
- Search hotel information.
- Return available hotel details.
- Report hotel unavailability.

## 5. Project Workflow

1. The user enters travel details in the React frontend.
2. The frontend sends the request to the FastAPI backend.
3. The Supervisor Agent receives the request.
4. The Supervisor Agent calls the Flight Agent and Hotel Agent.
5. Both agents search for available options.
6. The Supervisor Agent collects the responses.
7. If both services are available, the system returns a successful travel plan.
8. If a service is unavailable, the system returns a failure response.
9. The frontend displays the final result.

## 6. Installation and Setup

### Backend Setup

Navigate to the backend project folder.

Install the required Python packages:

pip install -r requirements.txt

Create a .env file and configure the required API key:

GROQ_API_KEY=your_api_key

Start the FastAPI server:

uvicorn main:app --reload

The backend will run at:

http://127.0.0.1:8000

### Frontend Setup

Navigate to the React frontend folder.

Install the dependencies:

npm install

Start the development server:

npm run dev

Open the local URL displayed in the terminal.

## 7. API Endpoint

### Plan Travel

Endpoint:

POST /plan-trip

Request body example:

{
  "request_type": "travel",
  "destination": "Goa",
  "date": "2026-12-05",
  "preferred_time": "Morning",
  "guests": 2,
  "budget": 10000
}

The frontend sends the request to the backend, where the Supervisor Agent coordinates the Flight Agent and Hotel Agent.

## 8. Response Handling

The system supports the following response types:

### Successful Response
Returns the available flight and hotel details.

### Flight Unavailable
Returns a failure message when no suitable flight is available.

### Hotel Unavailable
Returns a failure message when no suitable hotel is available.

### Both Services Unavailable
Returns a failure message when neither a suitable flight nor a hotel is available.

### Retry Handling
The Supervisor Agent can retry the search based on the configured retry limit.

## 9. Important Notes

- The current project may use mock flight and hotel data for testing.
- Actual flight bookings and hotel reservations require integration with external booking APIs.
- The API key must be stored securely in the backend environment.
- The frontend and backend must be running to test the complete application.

## 10. Future Enhancements

- Integrate real-time flight search APIs.
- Integrate hotel booking APIs.
- Add user authentication.
- Add booking confirmation and payment integration.
- Improve agent retry and error-handling mechanisms.
- Store travel history in a database.

## 11. Conclusion

The AI Travel Planner demonstrates how multiple agents can collaborate to solve a travel-planning problem.

The Supervisor Agent coordinates the Flight Agent and Hotel Agent, while the React frontend provides a user-friendly interface for submitting requests and viewing results.
