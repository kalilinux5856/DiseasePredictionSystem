import React, { useState } from "react";

const SymptomForm = () => {
  const [userInput, setUserInput] = useState("");
  const [prediction, setPrediction] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault(); // Prevent page reload

    setError(null); // Clear previous errors
    setPrediction(null); // Clear previous prediction

    try {
      const response = await fetch("http://localhost:5000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ symptom: userInput }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! Status: ${response.status}`);
      }

      const data = await response.json();
      setPrediction(data.predicted_disease);
    } catch (err) {
      console.error("Error fetching prediction:", err);
      setError("Failed to fetch prediction. Make sure the backend is running.");
    }
  };

  return (
    <div className="symptom-form">
      <h2>Disease Prediction System</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Enter your symptoms..."
          value={userInput}
          onChange={(e) => setUserInput(e.target.value)}
          required
        />
        <button type="submit">Predict</button>
      </form>

      {error && <p className="error">{error}</p>}

      {prediction && (
        <div className="result">
          <h3>Predicted Disease:</h3>
          <p>{prediction}</p>
        </div>
      )}
    </div>
  );
};

export default SymptomForm;
