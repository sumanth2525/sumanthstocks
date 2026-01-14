# SumanthStocks - Stock Market Watch & Fundamental Analysis

A comprehensive stock market watch website that tracks fundamental changes and provides rankings based on key financial metrics.

## Features

- **Real-time Stock Data**: Live price updates and market data
- **Fundamental Analysis**: Track key financial ratios and metrics
- **Stock Rankings**: Automated ranking system based on fundamentals
- **Trend Analysis**: Visual charts showing fundamental changes over time
- **Watchlist Management**: Personal stock watchlists
- **Alerts**: Notifications for significant fundamental changes

## Tech Stack

- **Frontend**: React.js, Chart.js, Tailwind CSS
- **Backend**: Python Flask, SQLAlchemy
- **Data Sources**: Alpha Vantage API, Yahoo Finance API
- **Database**: SQLite (development), PostgreSQL (production)

## Key Fundamental Metrics Tracked

### 1. Valuation Ratios
- **P/E Ratio**: Price-to-Earnings ratio (lower is better)
- **P/B Ratio**: Price-to-Book ratio (lower is better)
- **EV/EBITDA**: Enterprise Value to EBITDA (lower is better)
- **Price-to-Sales**: Price-to-Sales ratio (lower is better)

### 2. Financial Health
- **Debt-to-Equity**: Total debt relative to shareholders' equity (lower is better)
- **Current Ratio**: Current assets to current liabilities (higher is better)
- **Quick Ratio**: Liquid assets to current liabilities (higher is better)
- **Interest Coverage**: EBIT to interest expense (higher is better)

### 3. Profitability
- **ROE (Return on Equity)**: Net income relative to shareholders' equity (higher is better)
- **ROA (Return on Assets)**: Net income relative to total assets (higher is better)
- **Gross Margin**: Gross profit margin percentage (higher is better)
- **Net Margin**: Net profit margin percentage (higher is better)

### 4. Growth Metrics
- **Revenue Growth**: Year-over-year revenue growth (higher is better)
- **Earnings Growth**: Year-over-year earnings growth (higher is better)
- **Free Cash Flow Growth**: Growth in free cash flow (higher is better)

## Ranking System

The application uses a sophisticated ranking algorithm that:

1. **Weights different categories equally** (25% each):
   - Valuation metrics
   - Financial health
   - Profitability
   - Growth

2. **Scores each metric** based on optimal ranges:
   - Excellent: 80-100 points
   - Good: 60-79 points
   - Average: 40-59 points
   - Poor: 0-39 points

3. **Provides insights** on strengths, weaknesses, and improvement suggestions

4. **Updates rankings** automatically as fundamental data changes

## Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Quick Start (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SumanthStocks
   ```

2. **Run the startup script**
   ```bash
   python start.py
   ```
   This will automatically:
   - Install all dependencies
   - Start the backend server (http://localhost:5000)
   - Start the frontend server (http://localhost:3000)

### Manual Installation

1. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

3. **Environment Configuration**
   ```bash
   cp env.example .env
   # Edit .env with your API keys (optional)
   ```

4. **Database Setup**
   ```bash
   cd backend
   python app.py
   # This will create the database automatically
   ```

5. **Seed Sample Data (Optional)**
   ```bash
   cd backend
   python seed_data.py
   ```

6. **Start the Application**
   ```bash
   # Terminal 1 - Backend
   cd backend
   python app.py
   
   # Terminal 2 - Frontend
   cd frontend
   npm start
   ```

### API Keys (Optional)
For enhanced functionality, you can add API keys to your `.env` file:
- **Alpha Vantage**: Free tier available at https://www.alphavantage.co/
- **Yahoo Finance**: No API key required (uses public data)

## API Keys Required

- Alpha Vantage API Key (free tier available)
- Yahoo Finance API (optional, for additional data)

## Project Structure

```
SumanthStocks/
├── backend/
│   ├── app.py
│   ├── models/
│   ├── services/
│   └── utils/
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── data/
├── requirements.txt
└── README.md
```
