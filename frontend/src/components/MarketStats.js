import React, { useState, useEffect } from 'react';
import { Line } from 'react-chartjs-2';
import axios from 'axios';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const MarketStats = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMarketStats();
  }, []);

  const fetchMarketStats = async () => {
    try {
      const response = await axios.get('/api/market-overview');
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching market stats:', error);
    } finally {
      setLoading(false);
    }
  };

  const chartData = {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    datasets: [
      {
        label: 'Market Sentiment',
        data: [65, 72, 68, 75, 82, 78],
        borderColor: 'rgb(59, 130, 246)',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        tension: 0.4,
      },
      {
        label: 'Fundamental Score',
        data: [58, 65, 62, 70, 75, 72],
        borderColor: 'rgb(34, 197, 94)',
        backgroundColor: 'rgba(34, 197, 94, 0.1)',
        tension: 0.4,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: false,
      },
    },
    scales: {
      y: {
        beginAtZero: true,
        max: 100,
      },
    },
  };

  if (loading) {
    return (
      <div className="bg-white rounded-lg shadow-md border border-gray-200 p-6">
        <div className="animate-pulse">
          <div className="h-4 bg-gray-200 rounded w-1/3 mb-4"></div>
          <div className="h-64 bg-gray-200 rounded"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-lg shadow-md border border-gray-200 p-6">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Market Trends</h3>
      
      <div className="chart-container">
        <Line data={chartData} options={chartOptions} />
      </div>

      <div className="grid grid-cols-2 gap-4 mt-6">
        <div className="text-center">
          <p className="text-sm text-gray-500">Current Sentiment</p>
          <p className="text-2xl font-bold text-blue-600">78</p>
          <p className="text-xs text-green-600">+3.2%</p>
        </div>
        <div className="text-center">
          <p className="text-sm text-gray-500">Avg Fundamental Score</p>
          <p className="text-2xl font-bold text-green-600">72</p>
          <p className="text-xs text-green-600">+2.1%</p>
        </div>
      </div>

      <div className="mt-6 space-y-3">
        <div className="flex items-center justify-between">
          <span className="text-sm text-gray-600">Bullish Stocks</span>
          <span className="text-sm font-medium text-green-600">65%</span>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-sm text-gray-600">Bearish Stocks</span>
          <span className="text-sm font-medium text-red-600">15%</span>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-sm text-gray-600">Neutral</span>
          <span className="text-sm font-medium text-gray-600">20%</span>
        </div>
      </div>
    </div>
  );
};

export default MarketStats;
