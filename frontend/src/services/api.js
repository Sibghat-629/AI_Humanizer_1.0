import axios from 'axios';

const API_BASE = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE,
  timeout: 120000, // 2 min — LLM can be slow
  headers: { 'Content-Type': 'application/json' },
});

/**
 * Send content for AI detection + humanization.
 * @param {string} content   Text to analyze (max 5000 chars)
 * @param {string} intensity "light" | "balanced" | "aggressive"
 */
export async function humanizeContent(content, intensity = 'balanced') {
  const { data } = await api.post('/humanize', { content, intensity });
  return data;
}

export async function healthCheck() {
  const { data } = await api.get('/health');
  return data;
}

export default api;
