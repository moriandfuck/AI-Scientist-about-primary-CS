import axios from 'axios';
import { ResearchRequest, ResearchResult } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const conductResearch = async (request: ResearchRequest): Promise<ResearchResult> => {
  const response = await api.post<ResearchResult>('/api/research', request);
  return response.data;
};

export const healthCheck = async (): Promise<boolean> => {
  try {
    await api.get('/health');
    return true;
  } catch {
    return false;
  }
};
