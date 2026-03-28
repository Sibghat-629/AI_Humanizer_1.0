import React from 'react';

export default function Navbar() {
  return (
    <nav className="hm-navbar">
      <div className="hm-navbar-inner">
        {/* Logo */}
        <div className="hm-navbar-brand">
          <div className="hm-logo-icon">
            <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
              <defs>
                <linearGradient id="logoGrad" x1="0" y1="0" x2="28" y2="28">
                  <stop offset="0%" stopColor="#4f46e5"/>
                  <stop offset="100%" stopColor="#06b6d4"/>
                </linearGradient>
              </defs>
              <rect width="28" height="28" rx="8" fill="url(#logoGrad)"/>
              <path d="M8 14 L12 10 L16 14 L20 10" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" fill="none"/>
              <path d="M8 18 L12 14 L16 18 L20 14" stroke="rgba(255,255,255,0.5)" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" fill="none"/>
            </svg>
          </div>
          <span className="hm-logo-text">HumanizeAI</span>
          <span className="hm-badge-pro">PRO</span>
        </div>

        {/* Right side */}
        <div className="hm-navbar-right">
          <span className="hm-powered-by">
            Powered by <strong>Groq</strong> + <strong>LangGraph</strong>
          </span>
          <div className="hm-dot-indicator pulse-dot" />
        </div>
      </div>
    </nav>
  );
}
