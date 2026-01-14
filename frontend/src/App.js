import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import StockDetail from './pages/StockDetail';
import Rankings from './pages/Rankings';
import Watchlist from './pages/Watchlist';
import MarketOverview from './pages/MarketOverview';
import './App.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/stock/:symbol" element={<StockDetail />} />
            <Route path="/rankings" element={<Rankings />} />
            <Route path="/watchlist" element={<Watchlist />} />
            <Route path="/market-overview" element={<MarketOverview />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
