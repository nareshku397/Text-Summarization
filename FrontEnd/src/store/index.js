import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export async function getAllSummaries() {
  try {
    const response = await api.get('/summaries');
    if (!response.data.summaries || !Array.isArray(response.data.summaries)) {
      throw new Error('Invalid response format: expected an array of summaries');
    }
    return response.data.summaries.map(item => ({
      id: item.id,
      title: item.input_text?.substring(0, 30) + '...' || 'Untitled',
      preview: item.summary_text?.substring(0, 50) + '...' || 'No preview',
    }));
  } catch (error) {
    console.error('Failed to fetch summaries:', error);
    throw error;
  }
}

export async function getSummaryDetails(id) {
  if (!id) {
    throw new Error('Summary ID is required');
  }
  try {
    const response = await api.get(`/get_summary/${id}`);
    const data = response.data.summaries;
    console.log(data)
    const finalized_data = {
      originalText: data[0].input_text || '',
      summary: data[0].summary_text || '',
    };
    console.log(finalized_data)
    return finalized_data
  } catch (error) {
    console.error('Failed to fetch summary details:', error);
    throw error;
  }
}

export async function createSummary(text) {
  if (!text || !text.trim()) {
    throw new Error('Text is required');
  }
  try {
    const response = await api.post('/summarize', { text });
    const summary = response.data.summary;
    // const summ = response.data;
    return {
      id: response.data.id,
      title: summary.input_text?.substring(0, 30) + '...' || text.substring(0, 30) + '...',
      preview: summary.summary?.substring(0, 50) + '...' || 'Summary created',
      originalText: summary.input_text || text,
      summary: summary.summary || summary.summary || '',
    };
  } catch (error) {
    console.error('Failed to create summary:', error);
    throw error;
  }
}
