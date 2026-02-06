import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export interface DailyRate {
  date: string;
  rate: number;
  pct_change: number | null;
}

export interface SummaryResponse {
  start: string;
  end: string;
  from: string;
  to: string;
  start_rate: number;
  end_rate: number;
  total_pct_change: number | null;
  mean_rate: number;
  days: DailyRate[] | null;
}

export async function fetchSummary(
  start: string,
  end: string
): Promise<SummaryResponse> {
  const response = await axios.get<SummaryResponse>(`${API_BASE_URL}/summary`, {
    params: {
      start,
      end,
      breakdown: 'day',
    },
  });
  return response.data;
}
