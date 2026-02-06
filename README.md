# FX Rate API

EUR→USD exchange rate API with React frontend visualization.

![UI](./example_ui.png)



## Project Structure

- **`/backend`** - Python/FastAPI REST API using the Frankfurter public API
- **`/frontend`** - React + TypeScript app for visualizing exchange rate data

## Quick Start

### 1. Start the Backend

```bash
cd backend
poetry install
poetry run python main.py
```

The API runs on http://localhost:8000

### 2. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

The app runs on http://localhost:3000

### 3. Use the App

1. Open http://localhost:3000
2. Select a date range
3. Click "Fetch Rates" to view the EUR/USD exchange rate chart

## Backend Features

- **EUR→USD Exchange Rates**: Fetch historical exchange rate data
- **Frankfurter API Integration**: Real-time data from the Frankfurter public API
- **Local Fallback**: Automatic fallback to local JSON data when API is unavailable
- **In-Memory Caching**: 1-minute TTL cache to reduce API calls
- **Daily Breakdown**: Optional daily rate breakdown with percentage changes
- **Retry Logic**: Automatic retries with exponential backoff

## Frontend Features

- **Date Range Picker**: Select start and end dates
- **Interactive Chart**: Line chart showing EUR→USD rates over time
- **Tooltips**: Hover to see rate and percentage change
- **Summary Stats**: View start rate, end rate, mean rate, and total change
- **Loading & Error States**: Clear feedback during data fetching

## API Endpoints

### Health Check

```bash
curl http://localhost:8000/health
```

### Summary (Daily Breakdown)

```bash
curl "http://localhost:8000/summary?start=2024-01-02&end=2024-01-05&breakdown=day"
```

### Interactive API Documentation

Visit http://localhost:8000/docs for Swagger UI documentation.

## Configuration

Backend configuration via environment variables with `FX_` prefix:

| Variable | Default | Description |
|----------|---------|-------------|
| `FX_PORT` | 8000 | Server port |
| `FX_FRANKFURTER_BASE_URL` | https://api.frankfurter.dev | Frankfurter API URL |
| `FX_FRANKFURTER_TIMEOUT` | 10.0 | API timeout in seconds |
| `FX_RETRY_ATTEMPTS` | 3 | Number of retry attempts |
| `FX_CACHE_TTL_SECONDS` | 60 | Cache TTL in seconds |
| `FX_CACHE_MAX_SIZE` | 100 | Maximum cache entries |

## Running Tests

```bash
cd backend
poetry run pytest tests/ -v
```

