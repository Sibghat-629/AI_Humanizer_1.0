import React from 'react';

export default function DetectionScore({ score, details }) {
  const getScoreColor = (s) => {
    if (s <= 30) return 'var(--accent-emerald)';
    if (s <= 60) return 'var(--accent-amber)';
    return 'var(--accent-rose)';
  };

  const getScoreLabel = (s) => {
    if (s <= 20) return 'Likely Human';
    if (s <= 40) return 'Mostly Human';
    if (s <= 60) return 'Mixed Signals';
    if (s <= 80) return 'Likely AI';
    return 'Highly AI';
  };

  const scoreColor = getScoreColor(score);
  const circumference = 2 * Math.PI * 54;
  const offset = circumference - (score / 100) * circumference;

  return (
    <div className="glass-card hm-detection-panel">
      <div className="hm-panel-header">
        <div className="hm-panel-title">
          <span className="hm-panel-icon">🔍</span>
          <h2>AI Detection Analysis</h2>
        </div>
      </div>

      <div className="hm-score-section">
        {/* Circular gauge */}
        <div className="hm-score-gauge">
          <svg width="140" height="140" viewBox="0 0 140 140">
            {/* Background circle */}
            <circle
              cx="70" cy="70" r="54"
              fill="none"
              stroke="rgba(255,255,255,0.06)"
              strokeWidth="10"
            />
            {/* Score arc */}
            <circle
              cx="70" cy="70" r="54"
              fill="none"
              stroke={scoreColor}
              strokeWidth="10"
              strokeLinecap="round"
              strokeDasharray={circumference}
              strokeDashoffset={offset}
              transform="rotate(-90 70 70)"
              style={{
                transition: 'stroke-dashoffset 1.5s cubic-bezier(0.4,0,0.2,1)',
                filter: `drop-shadow(0 0 8px ${scoreColor})`
              }}
            />
            {/* Glow */}
            <circle
              cx="70" cy="70" r="40"
              fill="none"
              stroke={scoreColor}
              strokeWidth="0.5"
              opacity="0.3"
            />
          </svg>
          <div className="hm-score-value">
            <span className="hm-score-number" style={{ color: scoreColor }}>
              {Math.round(score)}
            </span>
            <span className="hm-score-unit">%</span>
          </div>
        </div>

        <div className="hm-score-meta">
          <span className="hm-score-label" style={{ color: scoreColor }}>
            {getScoreLabel(score)}
          </span>
          <span className="hm-score-subtitle">AI Probability Score</span>
        </div>
      </div>

      {/* Detail bars */}
      {details && details.length > 0 && (
        <div className="hm-detail-list">
          {details.map((d, i) => (
            <div key={i} className="hm-detail-item">
              <div className="hm-detail-header">
                <span className="hm-detail-cat">{d.category.replace(/_/g, ' ')}</span>
                <span className="hm-detail-score" style={{ color: getScoreColor(d.score * 100) }}>
                  {(d.score * 100).toFixed(0)}%
                </span>
              </div>
              <div className="hm-detail-bar-track">
                <div
                  className="hm-detail-bar-fill"
                  style={{
                    width: `${d.score * 100}%`,
                    background: getScoreColor(d.score * 100),
                  }}
                />
              </div>
              <p className="hm-detail-explain">{d.explanation}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
