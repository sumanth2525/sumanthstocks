import React from 'react';
import { Link } from 'react-router-dom';
import { TrendingUp, TrendingDown, Star, Award } from 'lucide-react';

const StockCard = ({ stock, rank }) => {
  const formatCurrency = (value) => {
    if (!value) return 'N/A';
    if (value >= 1e12) return `$${(value / 1e12).toFixed(2)}T`;
    if (value >= 1e9) return `$${(value / 1e9).toFixed(2)}B`;
    if (value >= 1e6) return `$${(value / 1e6).toFixed(2)}M`;
    return `$${value.toLocaleString()}`;
  };

  const formatPercentage = (value) => {
    if (!value) return 'N/A';
    return `${value > 0 ? '+' : ''}${value.toFixed(2)}%`;
  };

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 60) return 'text-blue-600 bg-blue-100';
    if (score >= 40) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getTrendIcon = (value) => {
    if (!value) return null;
    return value > 0 ? (
      <TrendingUp className="w-4 h-4 text-green-600" />
    ) : (
      <TrendingDown className="w-4 h-4 text-red-600" />
    );
  };

  return (
    <Link
      to={`/stock/${stock.symbol}`}
      className="block bg-white rounded-lg shadow-md border border-gray-200 p-6 hover:shadow-lg transition-all duration-200 card-hover"
    >
      {/* Header */}
      <div className="flex justify-between items-start mb-4">
        <div className="flex items-center space-x-3">
          {rank && (
            <div className="flex items-center justify-center w-8 h-8 bg-blue-100 rounded-full">
              <Award className="w-4 h-4 text-blue-600" />
            </div>
          )}
          <div>
            <h3 className="text-lg font-semibold text-gray-900">{stock.symbol}</h3>
            <p className="text-sm text-gray-600 truncate max-w-32">
              {stock.company_name || 'N/A'}
            </p>
          </div>
        </div>
        <div className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(stock.ranking_score)}`}>
          {stock.ranking_score?.toFixed(1) || 'N/A'}
        </div>
      </div>

      {/* Price and Change */}
      <div className="mb-4">
        <div className="flex items-center justify-between">
          <span className="text-2xl font-bold text-gray-900">
            ${stock.current_price?.toFixed(2) || 'N/A'}
          </span>
          <div className="flex items-center space-x-1">
            {getTrendIcon(stock.revenue_growth)}
            <span className={`text-sm font-medium ${
              stock.revenue_growth > 0 ? 'text-green-600' : 'text-red-600'
            }`}>
              {formatPercentage(stock.revenue_growth)}
            </span>
          </div>
        </div>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-2 gap-4 mb-4">
        <div>
          <p className="text-xs text-gray-500 uppercase tracking-wide">P/E Ratio</p>
          <p className="text-sm font-medium text-gray-900">
            {stock.pe_ratio?.toFixed(2) || 'N/A'}
          </p>
        </div>
        <div>
          <p className="text-xs text-gray-500 uppercase tracking-wide">ROE</p>
          <p className="text-sm font-medium text-gray-900">
            {stock.roe?.toFixed(2) || 'N/A'}%
          </p>
        </div>
        <div>
          <p className="text-xs text-gray-500 uppercase tracking-wide">Debt/Equity</p>
          <p className="text-sm font-medium text-gray-900">
            {stock.debt_to_equity?.toFixed(2) || 'N/A'}%
          </p>
        </div>
        <div>
          <p className="text-xs text-gray-500 uppercase tracking-wide">Current Ratio</p>
          <p className="text-sm font-medium text-gray-900">
            {stock.current_ratio?.toFixed(2) || 'N/A'}
          </p>
        </div>
      </div>

      {/* Market Cap */}
      <div className="flex items-center justify-between pt-3 border-t border-gray-100">
        <span className="text-xs text-gray-500">Market Cap</span>
        <span className="text-sm font-medium text-gray-900">
          {formatCurrency(stock.market_cap)}
        </span>
      </div>

      {/* Hover effect indicator */}
      <div className="absolute top-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity">
        <Star className="w-4 h-4 text-gray-400" />
      </div>
    </Link>
  );
};

export default StockCard;
