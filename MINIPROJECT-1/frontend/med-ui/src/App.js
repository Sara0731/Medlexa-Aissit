import React, { useState } from "react";
import "./App.css";

function App() {
  const [query, setQuery] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [context, setContext] = useState({
    age: "",
    gender: "",
    conditions: [],
    meds: ""
  });

  const handleCheckbox = (value) => {
    let updated = [...context.conditions];

    if (updated.includes(value)) {
      updated = updated.filter((item) => item !== value);
    } else {
      updated.push(value);
    }

    setContext({ ...context, conditions: updated });
  };

  const handleAsk = async () => {
    setError("");
    setAnswer("");

    if (!context.age || context.age < 1 || context.age > 120) {
      setError("Enter valid age");
      return;
    }

    if (!context.gender) {
      setError("Select gender");
      return;
    }

    if (!query.trim()) {
      setError("Enter your medical query");
      return;
    }

    setLoading(true);

    const contextText = `
Age: ${context.age},
Gender: ${context.gender},
Conditions: ${context.conditions.join(", ")},
Medications: ${context.meds}
`;

    try {
      const res = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query,
          context: contextText
        })
      });

      const data = await res.json();
      setAnswer(data.answer);
      setSources(data.sources);
    } catch {
      setError("Backend connection failed");
    }

    setLoading(false);
  };

  return (
    <div className="container">

      <div className="hero-bg"></div>
      <div className="blob blob1"></div>
      <div className="blob blob2"></div>
      <div className="blob blob3"></div>

      <div className="header-area">

        <div className="brand-box">
          <span className="penguin">🐧</span>
          <div>
            <h1 className="title">Medlexa Assist</h1>
            <p className="subtitle">
              AI Powered Smart Clinical Decision Support
            </p>
          </div>
        </div>

      </div>

      <div className="grid">

        <div className="panel">
          <h3>🧑‍⚕️ Patient Context</h3>

          <input
            type="number"
            placeholder="Age"
            min="1"
            max="120"
            onChange={(e) =>
              setContext({ ...context, age: e.target.value })
            }
          />

          <select
            onChange={(e) =>
              setContext({ ...context, gender: e.target.value })
            }
          >
            <option value="">Select Gender</option>
            <option>Male</option>
            <option>Female</option>
            <option>Other</option>
          </select>

          <div className="checkbox-group">
            <label>
              <input
                type="checkbox"
                onChange={() => handleCheckbox("Fever")}
              />
              Fever 🌡️
            </label>

            <label>
              <input
                type="checkbox"
                onChange={() => handleCheckbox("Hypertension")}
              />
              Hypertension ❤️
            </label>

            <label>
              <input
                type="checkbox"
                onChange={() => handleCheckbox("Diabetes")}
              />
              Diabetes 🍬
            </label>
          </div>

          <input
            placeholder="Current Medications"
            onChange={(e) =>
              setContext({ ...context, meds: e.target.value })
            }
          />

          <p className="note">
            ⚠️ Not a substitute for professional medical advice
          </p>
        </div>

        <div className="panel center-panel">
          <h3>💬 Clinical Query</h3>

          <textarea
            placeholder="Ask your medical question..."
            onChange={(e) => setQuery(e.target.value)}
          />

          <button onClick={handleAsk}>
            {loading ? "Analyzing..." : "Analyze with Medlexa"}
          </button>

          {error && <div className="error">{error}</div>}

          <div className="response">
            {answer ? (
              answer
            ) : (
              <span className="placeholder">
                Your intelligent result will appear here...
              </span>
            )}
          </div>
        </div>

        <div className="panel">
          <h3>📚 Retrieved Evidence</h3>

          {sources.length === 0 ? (
            <p className="placeholder">Sources appear here</p>
          ) : (
            sources.map((s, i) => (
              <div key={i} className="source-item">
                {s}
              </div>
            ))
          )}
        </div>

      </div>
    </div>
  );
}

export default App;