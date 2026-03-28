import React, { useState } from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';
import './App.css';
import Navbar from './components/Navbar';
import InputPanel from './components/InputPanel';
import DetectionScore from './components/DetectionScore';
import OutputPanel from './components/OutputPanel';
import LoadingAnimation from './components/LoadingAnimation';
import { humanizeContent } from './services/api';

export default function App() {
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async (content, intensity) => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await humanizeContent(content, intensity);
      setResult(data);
    } catch (err) {
      const msg =
        err.response?.data?.detail ||
        err.message ||
        'Something went wrong. Please try again.';
      setError(msg);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="hm-app">
      <Navbar />

      <main className="hm-main">
        {/* Hero tagline */}
        <section className="hm-hero">
          <h1 className="hm-hero-title">
            Transform <span className="hm-gradient-text">AI Content</span> Into
            <br />Authentically Human Writing
          </h1>
          <p className="hm-hero-subtitle">
            Advanced AI detection + Agentic RAG humanization powered by
            LangGraph, ChromaDB, and Groq's blazing-fast LLMs.
          </p>
        </section>

        {/* Main grid */}
        <div className="hm-grid">
          {/* Left — Input */}
          <div className="hm-grid-left">
            <InputPanel onSubmit={handleSubmit} isLoading={isLoading} />
          </div>

          {/* Right — Results */}
          <div className="hm-grid-right">
            {isLoading && <LoadingAnimation />}

            {error && (
              <div className="glass-card hm-error-card">
                <span className="hm-error-icon">⚠️</span>
                <p>{error}</p>
              </div>
            )}

            {result && !isLoading && (
              <>
                <DetectionScore
                  score={result.ai_detection_score}
                  details={result.detection_details}
                />
                <OutputPanel result={result} />
              </>
            )}

            {!result && !isLoading && !error && (
              <div className="glass-card hm-placeholder-card">
                <div className="hm-placeholder-icon">🚀</div>
                <h3>Ready to Humanize</h3>
                <p>Paste your content on the left, pick your intensity, and hit Detect &amp; Humanize.</p>
                <div className="hm-feature-grid">
                  <div className="hm-feature">
                    <span>🔬</span>
                    <strong>Custom Tools</strong>
                    <small>Pattern &amp; statistical analysis</small>
                  </div>
                  <div className="hm-feature">
                    <span>🧠</span>
                    <strong>LangGraph</strong>
                    <small>Multi-agent orchestration</small>
                  </div>
                  <div className="hm-feature">
                    <span>📚</span>
                    <strong>Agentic RAG</strong>
                    <small>ChromaDB human patterns</small>
                  </div>
                  <div className="hm-feature">
                    <span>⚡</span>
                    <strong>Groq LLM</strong>
                    <small>llama-3.3-70b at lightning speed</small>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="hm-footer">
        <p>
          Built with ❤️ using React · FastAPI · LangChain · LangGraph · ChromaDB · Groq
        </p>
      </footer>
    </div>
  );
}
