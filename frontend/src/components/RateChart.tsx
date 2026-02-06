import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';
import type { DailyRate } from '../api/summary';

interface RateChartProps {
  data: DailyRate[];
}

interface CustomTooltipProps {
  active?: boolean;
  payload?: Array<{ payload: DailyRate }>;
  label?: string;
}

function CustomTooltip({ active, payload, label }: CustomTooltipProps) {
  if (active && payload && payload.length) {
    const data = payload[0].payload;
    return (
      <div className="tooltip">
        <p className="tooltip-date">{label}</p>
        <p className="tooltip-rate">Rate: {data.rate.toFixed(4)}</p>
        {data.pct_change !== null && (
          <p className={`tooltip-change ${data.pct_change >= 0 ? 'positive' : 'negative'}`}>
            Change: {data.pct_change >= 0 ? '+' : ''}{data.pct_change.toFixed(2)}%
          </p>
        )}
      </div>
    );
  }
  return null;
}

export function RateChart({ data }: RateChartProps) {
  if (!data || data.length === 0) {
    return <p className="no-data">No data to display</p>;
  }

  const rates = data.map((d) => d.rate);
  const minRate = Math.min(...rates);
  const maxRate = Math.max(...rates);
  const padding = (maxRate - minRate) * 0.1 || 0.01;

  return (
    <ResponsiveContainer width="100%" height={400}>
      <LineChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 20 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
        <XAxis
          dataKey="date"
          tick={{ fontSize: 12 }}
          tickMargin={10}
        />
        <YAxis
          domain={[minRate - padding, maxRate + padding]}
          tick={{ fontSize: 12 }}
          tickFormatter={(value) => value.toFixed(4)}
          width={70}
        />
        <Tooltip content={<CustomTooltip />} />
        <Line
          type="monotone"
          dataKey="rate"
          stroke="#2563eb"
          strokeWidth={2}
          dot={{ r: 3, fill: '#2563eb' }}
          activeDot={{ r: 6, fill: '#1d4ed8' }}
        />
      </LineChart>
    </ResponsiveContainer>
  );
}
