import React, { useState } from 'react';

const MAX_CHARS = 5000;

const INTENSITY_OPTIONS = [
  { value: 'light', label: 'Light', desc: 'Minimal changes — fix obvious AI tells', icon: '🌊' },
  { value: 'balanced', label: 'Balanced', desc: 'Natural rewrite — best for most cases', icon: '⚡' },
  { value: 'aggressive', label: 'Aggressive', desc: 'Complete overhaul — casual human voice', icon: '🔥' },
];

export default function InputPanel({ onSubmit, isLoading }) {
  const [text, setText] = useState('');
  const [intensity, setIntensity] = useState('balanced');

  const charCount = text.length;
  const charPercent = (charCount / MAX_CHARS) * 100;
  const isOverLimit = charCount > MAX_CHARS;
  const isTooShort = charCount > 0 && charCount < 50;

  const handleSubmit = () => {
    if (!text.trim() || isOverLimit || isTooShort || isLoading) return;
    onSubmit(text, intensity);
  };

  return (
    <div className="glass-card hm-input-panel">
      {/* Header */}
      <div className="hm-panel-header">
        <div className="hm-panel-title">
          <span className="hm-panel-icon">📝</span>
          <h2>Paste Your Content</h2>
        </div>
        <div className={`hm-char-counter ${isOverLimit ? 'over-limit' : charPercent > 80 ? 'warn' : ''}`}>
          <span className="hm-char-count">{charCount.toLocaleString()}</span>
          <span className="hm-char-sep">/</span>
          <span className="hm-char-max">{MAX_CHARS.toLocaleString()}</span>
        </div>
      </div>

      {/* Progress bar */}
      <div className="hm-char-progress">
        <div
          className={`hm-char-progress-fill ${isOverLimit ? 'over' : charPercent > 80 ? 'warn' : ''}`}
          style={{ width: `${Math.min(charPercent, 100)}%` }}
        />
      </div>

      {/* Textarea */}
      <div className="hm-textarea-wrapper">
        <textarea
          id="content-input"
          className="hm-textarea"
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Paste the AI-generated content you want to humanize here...&#10;&#10;The system will analyze it for AI patterns, then rewrite it to sound naturally human while preserving all key information."
          rows={12}
          spellCheck={false}
        />
        {isTooShort && (
          <div className="hm-input-hint warn">
            ⚠ Minimum 50 characters for meaningful analysis
          </div>
        )}
      </div>

      {/* Intensity selector */}
      <div className="hm-intensity-section">
        <label className="hm-intensity-label">Humanization Intensity</label>
        <div className="hm-intensity-grid">
          {INTENSITY_OPTIONS.map((opt) => (
            <button
              key={opt.value}
              type="button"
              className={`hm-intensity-btn ${intensity === opt.value ? 'active' : ''}`}
              onClick={() => setIntensity(opt.value)}
            >
              <span className="hm-int-icon">{opt.icon}</span>
              <span className="hm-int-label">{opt.label}</span>
              <span className="hm-int-desc">{opt.desc}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Submit */}
      <button
        id="humanize-btn"
        className="hm-submit-btn"
        onClick={handleSubmit}
        disabled={!text.trim() || isOverLimit || isTooShort || isLoading}
      >
        {isLoading ? (
          <>
            <span className="hm-spinner" />
            Processing with AI Pipeline...
          </>
        ) : (
          <>
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path d="M10 2L18 10L10 18" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
              <path d="M2 10H18" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
            </svg>
            Detect &amp; Humanize
          </>
        )}
      </button>
    </div>
  );
}
