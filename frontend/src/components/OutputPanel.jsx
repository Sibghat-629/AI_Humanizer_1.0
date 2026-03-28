import React, { useState } from 'react';

export default function OutputPanel({ result }) {
  const [copied, setCopied] = useState(false);
  const [showOriginal, setShowOriginal] = useState(false);

  if (!result) return null;

  const {
    humanized_text,
    original_text,
    humanization_applied,
    improvements,
    word_count_original,
    word_count_humanized,
    rag_patterns_used,
  } = result;

  const displayText = showOriginal ? original_text : humanized_text;
  const wordDiff = word_count_humanized - word_count_original;

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(humanized_text);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Fallback
      const ta = document.createElement('textarea');
      ta.value = humanized_text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  return (
    <div className="glass-card hm-output-panel">
      {/* Header */}
      <div className="hm-panel-header">
        <div className="hm-panel-title">
          <span className="hm-panel-icon">✨</span>
          <h2>{humanization_applied ? 'Humanized Content' : 'Analysis Complete'}</h2>
        </div>
        <div className="hm-output-actions">
          {humanization_applied && (
            <button
              className={`hm-toggle-btn ${showOriginal ? 'active' : ''}`}
              onClick={() => setShowOriginal(!showOriginal)}
            >
              {showOriginal ? '📄 Original' : '✨ Humanized'}
            </button>
          )}
          <button
            id="copy-btn"
            className={`hm-copy-btn ${copied ? 'copied' : ''}`}
            onClick={handleCopy}
          >
            {copied ? '✓ Copied!' : '📋 Copy'}
          </button>
        </div>
      </div>

      {/* Stats bar */}
      <div className="hm-stats-bar">
        <div className="hm-stat">
          <span className="hm-stat-value">{word_count_original}</span>
          <span className="hm-stat-label">Original Words</span>
        </div>
        <div className="hm-stat">
          <span className="hm-stat-value">{word_count_humanized}</span>
          <span className="hm-stat-label">Output Words</span>
        </div>
        <div className="hm-stat">
          <span className={`hm-stat-value ${wordDiff >= 0 ? 'positive' : 'negative'}`}>
            {wordDiff >= 0 ? '+' : ''}{wordDiff}
          </span>
          <span className="hm-stat-label">Difference</span>
        </div>
        <div className="hm-stat">
          <span className="hm-stat-value accent">{rag_patterns_used}</span>
          <span className="hm-stat-label">RAG Patterns</span>
        </div>
      </div>

      {/* Content display */}
      <div className="hm-output-content">
        <pre className="hm-output-text">{displayText}</pre>
      </div>

      {/* Improvements */}
      {improvements && improvements.length > 0 && (
        <div className="hm-improvements">
          <h3 className="hm-improvements-title">
            <span>🛠</span> Improvements Applied
          </h3>
          <div className="hm-improvement-tags">
            {improvements.map((imp, i) => (
              <span key={i} className="hm-improvement-tag">{imp}</span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
