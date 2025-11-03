const express = require('express');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 8080;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend-service:3000';

app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', service: 'frontend', timestamp: new Date().toISOString() });
});

// Proxy API requests to backend
app.get('/api/*', async (req, res) => {
  try {
    const response = await fetch(`${BACKEND_URL}${req.path}`);
    const data = await response.json();
    res.json(data);
  } catch (error) {
    console.error('Backend request failed:', error);
    res.status(500).json({ error: 'Backend service unavailable' });
  }
});

app.post('/api/*', async (req, res) => {
  try {
    const response = await fetch(`${BACKEND_URL}${req.path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    });
    const data = await response.json();
    res.json(data);
  } catch (error) {
    console.error('Backend request failed:', error);
    res.status(500).json({ error: 'Backend service unavailable' });
  }
});

app.delete('/api/*', async (req, res) => {
  try {
    const response = await fetch(`${BACKEND_URL}${req.path}`, {
      method: 'DELETE'
    });
    const data = await response.json();
    res.json(data);
  } catch (error) {
    console.error('Backend request failed:', error);
    res.status(500).json({ error: 'Backend service unavailable' });
  }
});

app.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 Frontend server running on port ${PORT}`);
  console.log(`🔗 Backend URL: ${BACKEND_URL}`);
});

