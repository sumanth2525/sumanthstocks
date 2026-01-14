import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import time

class StockService:
    def __init__(self):
        self.cache = {}
        self.cache_timeout = 300  # 5 minutes
    
    def get_stock_info(self, symbol):
        """Get basic stock information"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            return {
                'symbol': symbol.upper(),
                'company_name': info.get('longName', ''),
                'sector': info.get('sector', ''),
                'industry': info.get('industry', ''),
                'current_price': info.get('currentPrice', 0),
                'market_cap': info.get('marketCap', 0),
                'volume': info.get('volume', 0),
                'avg_volume': info.get('averageVolume', 0),
                'day_high': info.get('dayHigh', 0),
                'day_low': info.get('dayLow', 0),
                'year_high': info.get('fiftyTwoWeekHigh', 0),
                'year_low': info.get('fiftyTwoWeekLow', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'beta': info.get('beta', 0)
            }
        except Exception as e:
            print(f"Error getting stock info for {symbol}: {e}")
            return None
    
    def get_historical_data(self, symbol, period='1y'):
        """Get historical price data"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            return [{
                'date': index.strftime('%Y-%m-%d'),
                'open': row['Open'],
                'high': row['High'],
                'low': row['Low'],
                'close': row['Close'],
                'volume': row['Volume']
            } for index, row in hist.iterrows()]
        except Exception as e:
            print(f"Error getting historical data for {symbol}: {e}")
            return []
    
    def get_live_price(self, symbol):
        """Get current live price"""
        try:
            ticker = yf.Ticker(symbol)
            return ticker.info.get('currentPrice', 0)
        except Exception as e:
            print(f"Error getting live price for {symbol}: {e}")
            return None
    
    def get_volume_data(self, symbol, period='1mo'):
        """Get volume analysis data"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if hist.empty:
                return None
            
            avg_volume = hist['Volume'].mean()
            current_volume = hist['Volume'].iloc[-1]
            
            return {
                'current_volume': current_volume,
                'average_volume': avg_volume,
                'volume_ratio': current_volume / avg_volume if avg_volume > 0 else 0,
                'volume_trend': 'High' if current_volume > avg_volume * 1.5 else 'Normal' if current_volume > avg_volume * 0.5 else 'Low'
            }
        except Exception as e:
            print(f"Error getting volume data for {symbol}: {e}")
            return None
    
    def get_price_change(self, symbol, period='1d'):
        """Get price change over specified period"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if len(hist) < 2:
                return None
            
            start_price = hist['Close'].iloc[0]
            end_price = hist['Close'].iloc[-1]
            change = end_price - start_price
            change_percent = (change / start_price) * 100 if start_price > 0 else 0
            
            return {
                'start_price': start_price,
                'end_price': end_price,
                'change': change,
                'change_percent': change_percent,
                'trend': 'Up' if change > 0 else 'Down' if change < 0 else 'Flat'
            }
        except Exception as e:
            print(f"Error getting price change for {symbol}: {e}")
            return None
    
    def get_technical_indicators(self, symbol, period='1y'):
        """Get basic technical indicators"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if hist.empty:
                return None
            
            # Calculate moving averages
            hist['SMA_20'] = hist['Close'].rolling(window=20).mean()
            hist['SMA_50'] = hist['Close'].rolling(window=50).mean()
            hist['SMA_200'] = hist['Close'].rolling(window=200).mean()
            
            # Calculate RSI
            delta = hist['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            hist['RSI'] = 100 - (100 / (1 + rs))
            
            current_price = hist['Close'].iloc[-1]
            sma_20 = hist['SMA_20'].iloc[-1]
            sma_50 = hist['SMA_50'].iloc[-1]
            sma_200 = hist['SMA_200'].iloc[-1]
            rsi = hist['RSI'].iloc[-1]
            
            return {
                'current_price': current_price,
                'sma_20': sma_20,
                'sma_50': sma_50,
                'sma_200': sma_200,
                'rsi': rsi,
                'price_vs_sma20': (current_price / sma_20 - 1) * 100 if sma_20 else 0,
                'price_vs_sma50': (current_price / sma_50 - 1) * 100 if sma_50 else 0,
                'price_vs_sma200': (current_price / sma_200 - 1) * 100 if sma_200 else 0,
                'trend_20': 'Bullish' if current_price > sma_20 else 'Bearish',
                'trend_50': 'Bullish' if current_price > sma_50 else 'Bearish',
                'trend_200': 'Bullish' if current_price > sma_200 else 'Bearish',
                'rsi_status': 'Overbought' if rsi > 70 else 'Oversold' if rsi < 30 else 'Neutral'
            }
        except Exception as e:
            print(f"Error getting technical indicators for {symbol}: {e}")
            return None
    
    def get_earnings_calendar(self, symbol):
        """Get upcoming earnings information"""
        try:
            ticker = yf.Ticker(symbol)
            calendar = ticker.calendar
            
            if calendar is None or calendar.empty:
                return None
            
            return {
                'next_earnings_date': calendar.index[0].strftime('%Y-%m-%d') if len(calendar) > 0 else None,
                'estimated_eps': calendar['Earnings Average'].iloc[0] if len(calendar) > 0 else None,
                'estimated_revenue': calendar['Revenue Average'].iloc[0] if len(calendar) > 0 else None
            }
        except Exception as e:
            print(f"Error getting earnings calendar for {symbol}: {e}")
            return None
    
    def get_analyst_recommendations(self, symbol):
        """Get analyst recommendations"""
        try:
            ticker = yf.Ticker(symbol)
            recommendations = ticker.recommendations
            
            if recommendations is None or recommendations.empty:
                return None
            
            # Get latest recommendations
            latest = recommendations.tail(10)
            
            return {
                'total_analysts': len(latest),
                'buy_count': len(latest[latest['To Grade'] == 'Buy']),
                'hold_count': len(latest[latest['To Grade'] == 'Hold']),
                'sell_count': len(latest[latest['To Grade'] == 'Sell']),
                'strong_buy_count': len(latest[latest['To Grade'] == 'Strong Buy']),
                'strong_sell_count': len(latest[latest['To Grade'] == 'Strong Sell']),
                'consensus': latest['To Grade'].mode().iloc[0] if not latest['To Grade'].mode().empty else 'Hold'
            }
        except Exception as e:
            print(f"Error getting analyst recommendations for {symbol}: {e}")
            return None
