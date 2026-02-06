import { useState } from 'react';
import './App.css';
import { RateChart } from './components/RateChart';
import { fetchSummary, type SummaryResponse } from './api/summary';

function getDefaultDates() {
  const end = new Date();
  const start = new Date();
  start.setMonth(start.getMonth() - 1);
  return {
    start: start.toISOString().split('T')[0],
    end: end.toISOString().split('T')[0],
  };
}

function App() {
  const defaults = getDefaultDates();
  const [startDate, setStartDate] = useState(defaults.start);
  const [endDate, setEndDate] = useState(defaults.end);
  const [data, setData] = useState<SummaryResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleFetch = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await fetchSummary(startDate, endDate);
      setData(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch data');
      setData(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header>
        <h1>EUR/USD Exchange Rate</h1>
        <p className="subtitle">Historical exchange rate visualization</p>
      </header>

      <div className="controls">
        <div className="date-inputs">
          <label>
            Start Date
            <input
              type="date"
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
            />
          </label>
          <label>
            End Date
            <input
              type="date"
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
            />
          </label>
        </div>
        <button onClick={handleFetch} disabled={loading}>
          {loading ? 'Loading...' : 'Fetch Rates'}
        </button>
      </div>

      {error && <div className="error">{error}</div>}

      {data && (
        <>
          <div className="chart-container">
            <RateChart data={data.days || []} />
          </div>

          <div className="summary">
            <h2>Summary</h2>
            <div className="summary-grid">
              <div className="summary-item">
                <span className="label">Start Rate</span>
                <span className="value">{data.start_rate.toFixed(4)}</span>
              </div>
              <div className="summary-item">
                <span className="label">End Rate</span>
                <span className="value">{data.end_rate.toFixed(4)}</span>
              </div>
              <div className="summary-item">
                <span className="label">Mean Rate</span>
                <span className="value">{data.mean_rate.toFixed(4)}</span>
              </div>
              <div className="summary-item">
                <span className="label">Total Change</span>
                <span className={`value ${(data.total_pct_change ?? 0) >= 0 ? 'positive' : 'negative'}`}>
                  {data.total_pct_change !== null
                    ? `${data.total_pct_change >= 0 ? '+' : ''}${data.total_pct_change.toFixed(2)}%`
                    : 'N/A'}
                </span>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
}

export default App;
