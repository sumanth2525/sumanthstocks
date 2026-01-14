import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { 
  Trophy, 
  TrendingUp, 
  TrendingDown, 
  Filter,
  RefreshCw,
  ArrowUpRight
} from 'lucide-react';
import axios from 'axios';
import StockCard from '../components/StockCard';

const Rankings = () => {
  const [rankings, setRankings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filter, setFilter] = useState('all');
  const [sortBy, setSortBy] = useState('ranking');

  useEffect(() => {
    fetchRankings();
  }, []);

  const fetchRankings = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await axios.get('/api/rankings');
      setRankings(response.data);
    } catch (err) {
      setError('Failed to load rankings');
      console.error('Rankings fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  const filteredRankings = rankings.filter(stock => {
    if (filter === 'all') return true;
    if (filter === 'top') return stock.ranking_score >= 80;
    if (filter === 'good') return stock.ranking_score >= 60 && stock.ranking_score < 80;
    if (filter === 'average') return stock.ranking_score >= 40 && stock.ranking_score < 60;
    if (filter === 'poor') return stock.ranking_score < 40;
    return true;
  });

  const sortedRankings = [...filteredRankings].sort((a, b) => {
    switch (sortBy) {
      case 'ranking':
        return a.ranking_score - b.ranking_score;
      case 'price':
        return b.current_price - a.current_price;
      case 'pe':
        return a.pe_ratio - b.pe_ratio;
      case 'roe':
        return b.roe - a.roe;
      default:
        return b.ranking_score - a.ranking_score;
    }
  });

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-96">
        <div className="flex items-center space-x-2">
          <RefreshCw className="w-6 h-6 animate-spin text-blue-600" />
          <span className="text-gray-600">Loading rankings...</span>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex items-center justify-center min-h-96">
        <div className="text-center">
          <div className="text-red-600 mb-4">{error}</div>
          <button
            onClick={fetchRankings}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Stock Rankings</h1>
          <p className="text-gray-600 mt-2">Ranked by fundamental analysis and performance</p>
        </div>
        <button
          onClick={fetchRankings}
          className="flex items-center space-x-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
        >
          <RefreshCw className="w-4 h-4" />
          <span>Refresh</span>
        </button>
      </div>

      {/* Filters */}
      <div className="bg-white rounded-lg shadow-md border border-gray-200 p-6">
        <div className="flex flex-wrap gap-4 items-center">
          <div className="flex items-center space-x-2">
            <Filter className="w-4 h-4 text-gray-600" />
            <span className="text-sm font-medium text-gray-700">Filter:</span>
          </div>
          
          <button
            onClick={() => setFilter('all')}
            className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
              filter === 'all'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            All ({rankings.length})
          </button>
          
          <button
            onClick={() => setFilter('top')}
            className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
              filter === 'top'
                ? 'bg-green-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Top Performers ({rankings.filter(s => s.ranking_score >= 80).length})
          </button>
          
          <button
            onClick={() => setFilter('good')}
            className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
              filter === 'good'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Good ({rankings.filter(s => s.ranking_score >= 60 && s.ranking_score < 80).length})
          </button>
          
          <button
            onClick={() => setFilter('average')}
            className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
              filter === 'average'
                ? 'bg-yellow-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Average ({rankings.filter(s => s.ranking_score >= 40 && s.ranking_score < 60).length})
          </button>
          
          <button
            onClick={() => setFilter('poor')}
            className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
              filter === 'poor'
                ? 'bg-red-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Poor ({rankings.filter(s => s.ranking_score < 40).length})
          </button>
        </div>

        <div className="mt-4 flex items-center space-x-4">
          <span className="text-sm font-medium text-gray-700">Sort by:</span>
          <select
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            className="px-3 py-1 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="ranking">Ranking Score</option>
            <option value="price">Price</option>
            <option value="pe">P/E Ratio</option>
            <option value="roe">ROE</option>
          </select>
        </div>
      </div>

      {/* Rankings Grid */}
      <div className="bg-white rounded-lg shadow-md border border-gray-200">
        <div className="p-6 border-b border-gray-200">
          <div className="flex justify-between items-center">
            <h2 className="text-xl font-semibold text-gray-900">
              {filter === 'all' ? 'All Stocks' : 
               filter === 'top' ? 'Top Performers' :
               filter === 'good' ? 'Good Performers' :
               filter === 'average' ? 'Average Performers' : 'Poor Performers'}
            </h2>
            <div className="flex items-center space-x-2 text-sm text-gray-600">
              <Trophy className="w-4 h-4" />
              <span>{sortedRankings.length} stocks</span>
            </div>
          </div>
        </div>
        
        <div className="p-6">
          {sortedRankings.length > 0 ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {sortedRankings.map((stock, index) => (
                <div key={stock.symbol} className="relative">
                  <StockCard stock={stock} rank={index + 1} />
                  {index < 3 && (
                    <div className="absolute -top-2 -left-2 w-8 h-8 bg-gradient-to-r from-yellow-400 to-orange-500 rounded-full flex items-center justify-center text-white font-bold text-sm">
                      {index + 1}
                    </div>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8">
              <p className="text-gray-500">No stocks match the current filter</p>
            </div>
          )}
        </div>
      </div>

      {/* Ranking Legend */}
      <div className="bg-white rounded-lg shadow-md border border-gray-200 p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Ranking Legend</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h4 className="font-medium text-gray-900 mb-3">Score Ranges</h4>
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-sm text-gray-600">80-100</span>
                <span className="text-sm font-medium text-green-600">Excellent</span>
              </div>
              <div className="flex items-center justify-between">
                <span className="text-sm text-gray-600">60-79</span>
                <span className="text-sm font-medium text-blue-600">Good</span>
              </div>
              <div className="flex items-center justify-between">
                <span className="text-sm text-gray-600">40-59</span>
                <span className="text-sm font-medium text-yellow-600">Average</span>
              </div>
              <div className="flex items-center justify-between">
                <span className="text-sm text-gray-600">0-39</span>
                <span className="text-sm font-medium text-red-600">Poor</span>
              </div>
            </div>
          </div>
          
          <div>
            <h4 className="font-medium text-gray-900 mb-3">Key Metrics</h4>
            <div className="space-y-2 text-sm text-gray-600">
              <p><strong>P/E Ratio:</strong> Price-to-Earnings ratio (lower is better)</p>
              <p><strong>ROE:</strong> Return on Equity (higher is better)</p>
              <p><strong>Debt/Equity:</strong> Debt-to-Equity ratio (lower is better)</p>
              <p><strong>Current Ratio:</strong> Liquidity measure (higher is better)</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Rankings;
