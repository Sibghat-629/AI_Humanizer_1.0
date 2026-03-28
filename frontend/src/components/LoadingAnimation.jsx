import React from 'react';

const STEPS = [
  { label: 'Analyzing', desc: 'Running pattern & statistical analyzers...', icon: '🔬' },
  { label: 'Detecting', desc: 'AI detection via Groq LLM...', icon: '🤖' },
  { label: 'Retrieving', desc: 'Fetching human patterns from ChromaDB RAG...', icon: '📚' },
  { label: 'Rewriting', desc: 'Humanizing content with LangGraph agents...', icon: '✍️' },
  { label: 'Verifying', desc: 'Quality check on humanized output...', icon: '✅' },
];

export default function LoadingAnimation() {
  return (
    <div className="glass-card hm-loading-panel">
      <div className="hm-loading-header">
        <div className="hm-loading-orb">
          <div className="hm-orb-ring ring-1" />
          <div className="hm-orb-ring ring-2" />
          <div className="hm-orb-ring ring-3" />
          <div className="hm-orb-core" />
        </div>
        <h2 className="hm-loading-title">Processing Your Content</h2>
        <p className="hm-loading-subtitle">LangGraph pipeline in progress — this takes 15-30 seconds</p>
      </div>

      <div className="hm-pipeline-steps">
        {STEPS.map((step, i) => (
          <div
            key={i}
            className="hm-pipeline-step"
            style={{ animationDelay: `${i * 1.5}s` }}
          >
            <div className="hm-step-indicator">
              <span className="hm-step-icon">{step.icon}</span>
              <div className="hm-step-line" />
            </div>
            <div className="hm-step-content">
              <span className="hm-step-label">{step.label}</span>
              <span className="hm-step-desc">{step.desc}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
