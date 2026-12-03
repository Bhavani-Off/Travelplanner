
import { useState } from "react";

import TravelForm from "./components/travel-form/TravelForm";
import TravelResult from "./components/TravelResult/TravelResult";

import "./App.css";

function App() {
  const [result, setResult] = useState<any>(null);

  return (
    <div className="app">
      {/* MAIN CONTENT */}
      <div className="travel-layout">
        {/* LEFT SIDE - TRAVEL PLANNER */}
        <section className="form-section">
          <TravelForm onResult={setResult} />
        </section>

        {/* RIGHT SIDE - TRAVEL RESPONSE */}
        <section className="result-section">
          {result ? (
            <TravelResult result={result} />
          ) : (
            <div className="welcome-card">

              <div className="welcome-image">
                <span className="globe">🌍</span>
                <span className="plane">✈️</span>
              </div>

              <span className="welcome-label">
                YOUR JOURNEY STARTS HERE
              </span>

              <h2>Where would you like to go?</h2>

              <p className="welcome-description">
                Enter your travel details and let our AI agents
                find suitable flights and hotels within your budget.
                Your next adventure is just one step away!
              </p>

              <div className="welcome-steps">

                <div className="welcome-step">
                  <span className="step-number">01</span>

                  <div>
                    <h4>Enter your travel details</h4>
                    <p>Choose your destination, dates and guests.</p>
                  </div>
                </div>

                <div className="welcome-step">
                  <span className="step-number">02</span>

                  <div>
                    <h4>AI searches for you</h4>
                    <p>Flight and hotel agents find suitable options.</p>
                  </div>
                </div>

                <div className="welcome-step">
                  <span className="step-number">03</span>

                  <div>
                    <h4>Get your travel plan</h4>
                    <p>View your travel details and budget summary.</p>
                  </div>
                </div>

              </div>

              <div className="welcome-footer">
                <span>✦</span>
                Smart planning. Better journeys.
              </div>

            </div>
          )}
        </section>
      </div>

    </div>
  );
}

export default App;
