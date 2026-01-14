from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import yfinance as yf
import pandas as pd
import numpy as np
from services.stock_service import StockService
from services.fundamental_analyzer import FundamentalAnalyzer
from services.ranking_service import RankingService

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stocks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
CORS(app)

# Initialize services
stock_service = StockService()
fundamental_analyzer = FundamentalAnalyzer()
ranking_service = RankingService()

# Database Models
class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    symbol = db.Column(db.String(10), unique=True, nullable=False)
    company_name = db.Column(db.String(200))
    sector = db.Column(db.String(100))
    industry = db.Column(db.String(100))
    current_price = db.Column(db.Float)
    market_cap = db.Column(db.Float)
    pe_ratio = db.Column(db.Float)
    pb_ratio = db.Column(db.Float)
    debt_to_equity = db.Column(db.Float)
    roe = db.Column(db.Float)
    roa = db.Column(db.Float)
    current_ratio = db.Column(db.Float)
    quick_ratio = db.Column(db.Float)
    gross_margin = db.Column(db.Float)
    net_margin = db.Column(db.Float)
    revenue_growth = db.Column(db.Float)
    earnings_growth = db.Column(db.Float)
    free_cash_flow = db.Column(db.Float)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
    ranking_score = db.Column(db.Float, default=0.0)

class StockHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    stock_id = db.Column(db.Integer, db.ForeignKey('stock.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    price = db.Column(db.Float)
    volume = db.Column(db.Integer)
    pe_ratio = db.Column(db.Float)
    pb_ratio = db.Column(db.Float)
    debt_to_equity = db.Column(db.Float)
    roe = db.Column(db.Float)
    roa = db.Column(db.Float)
    current_ratio = db.Column(db.Float)
    quick_ratio = db.Column(db.Float)
    gross_margin = db.Column(db.Float)
    net_margin = db.Column(db.Float)
    revenue_growth = db.Column(db.Float)
    earnings_growth = db.Column(db.Float)
    free_cash_flow = db.Column(db.Float)

# API Routes
@app.route('/api/stocks', methods=['GET'])
def get_stocks():
    """Get all stocks with their fundamental data"""
    try:
        stocks = Stock.query.all()
        return jsonify([{
            'id': stock.id,
            'symbol': stock.symbol,
            'company_name': stock.company_name,
            'sector': stock.sector,
            'industry': stock.industry,
            'current_price': stock.current_price,
            'market_cap': stock.market_cap,
            'pe_ratio': stock.pe_ratio,
            'pb_ratio': stock.pb_ratio,
            'debt_to_equity': stock.debt_to_equity,
            'roe': stock.roe,
            'roa': stock.roa,
            'current_ratio': stock.current_ratio,
            'quick_ratio': stock.quick_ratio,
            'gross_margin': stock.gross_margin,
            'net_margin': stock.net_margin,
            'revenue_growth': stock.revenue_growth,
            'earnings_growth': stock.earnings_growth,
            'free_cash_flow': stock.free_cash_flow,
            'ranking_score': stock.ranking_score,
            'last_updated': stock.last_updated.isoformat()
        } for stock in stocks])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stocks/<symbol>', methods=['GET'])
def get_stock(symbol):
    """Get specific stock data"""
    try:
        stock = Stock.query.filter_by(symbol=symbol.upper()).first()
        if not stock:
            return jsonify({'error': 'Stock not found'}), 404
        
        # Get historical data
        history = StockHistory.query.filter_by(stock_id=stock.id).order_by(StockHistory.date.desc()).limit(30).all()
        
        return jsonify({
            'stock': {
                'id': stock.id,
                'symbol': stock.symbol,
                'company_name': stock.company_name,
                'sector': stock.sector,
                'industry': stock.industry,
                'current_price': stock.current_price,
                'market_cap': stock.market_cap,
                'pe_ratio': stock.pe_ratio,
                'pb_ratio': stock.pb_ratio,
                'debt_to_equity': stock.debt_to_equity,
                'roe': stock.roe,
                'roa': stock.roa,
                'current_ratio': stock.current_ratio,
                'quick_ratio': stock.quick_ratio,
                'gross_margin': stock.gross_margin,
                'net_margin': stock.net_margin,
                'revenue_growth': stock.revenue_growth,
                'earnings_growth': stock.earnings_growth,
                'free_cash_flow': stock.free_cash_flow,
                'ranking_score': stock.ranking_score,
                'last_updated': stock.last_updated.isoformat()
            },
            'history': [{
                'date': h.date.isoformat(),
                'price': h.price,
                'volume': h.volume,
                'pe_ratio': h.pe_ratio,
                'pb_ratio': h.pb_ratio,
                'debt_to_equity': h.debt_to_equity,
                'roe': h.roe,
                'roa': h.roa,
                'current_ratio': h.current_ratio,
                'quick_ratio': h.quick_ratio,
                'gross_margin': h.gross_margin,
                'net_margin': h.net_margin,
                'revenue_growth': h.revenue_growth,
                'earnings_growth': h.earnings_growth,
                'free_cash_flow': h.free_cash_flow
            } for h in history]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stocks/<symbol>/fundamentals', methods=['POST'])
def update_stock_fundamentals(symbol):
    """Update stock fundamental data"""
    try:
        stock = Stock.query.filter_by(symbol=symbol.upper()).first()
        if not stock:
            return jsonify({'error': 'Stock not found'}), 404
        
        # Get latest fundamental data
        fundamental_data = fundamental_analyzer.get_fundamentals(symbol)
        
        # Update stock data
        for key, value in fundamental_data.items():
            if hasattr(stock, key):
                setattr(stock, key, value)
        
        stock.last_updated = datetime.utcnow()
        
        # Calculate new ranking score
        stock.ranking_score = ranking_service.calculate_ranking_score(fundamental_data)
        
        # Save to history
        history_entry = StockHistory(
            stock_id=stock.id,
            date=datetime.utcnow().date(),
            price=stock.current_price,
            pe_ratio=stock.pe_ratio,
            pb_ratio=stock.pb_ratio,
            debt_to_equity=stock.debt_to_equity,
            roe=stock.roe,
            roa=stock.roa,
            current_ratio=stock.current_ratio,
            quick_ratio=stock.quick_ratio,
            gross_margin=stock.gross_margin,
            net_margin=stock.net_margin,
            revenue_growth=stock.revenue_growth,
            earnings_growth=stock.earnings_growth,
            free_cash_flow=stock.free_cash_flow
        )
        
        db.session.add(history_entry)
        db.session.commit()
        
        return jsonify({'message': 'Stock fundamentals updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rankings', methods=['GET'])
def get_rankings():
    """Get stock rankings based on fundamentals"""
    try:
        stocks = Stock.query.order_by(Stock.ranking_score.desc()).all()
        return jsonify([{
            'rank': i + 1,
            'symbol': stock.symbol,
            'company_name': stock.company_name,
            'ranking_score': stock.ranking_score,
            'current_price': stock.current_price,
            'pe_ratio': stock.pe_ratio,
            'roe': stock.roe,
            'debt_to_equity': stock.debt_to_equity,
            'current_ratio': stock.current_ratio,
            'revenue_growth': stock.revenue_growth
        } for i, stock in enumerate(stocks)])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_stocks():
    """Search stocks by symbol or company name"""
    try:
        query = request.args.get('q', '').upper()
        if len(query) < 2:
            return jsonify([])
        
        stocks = Stock.query.filter(
            (Stock.symbol.like(f'%{query}%')) |
            (Stock.company_name.like(f'%{query}%'))
        ).limit(10).all()
        
        return jsonify([{
            'symbol': stock.symbol,
            'company_name': stock.company_name,
            'sector': stock.sector,
            'current_price': stock.current_price,
            'ranking_score': stock.ranking_score
        } for stock in stocks])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/market-overview', methods=['GET'])
def get_market_overview():
    """Get market overview statistics"""
    try:
        stocks = Stock.query.all()
        
        if not stocks:
            return jsonify({'error': 'No stocks found'}), 404
        
        # Calculate market statistics
        total_market_cap = sum(stock.market_cap or 0 for stock in stocks)
        avg_pe_ratio = np.mean([stock.pe_ratio or 0 for stock in stocks if stock.pe_ratio])
        avg_roe = np.mean([stock.roe or 0 for stock in stocks if stock.roe])
        avg_debt_to_equity = np.mean([stock.debt_to_equity or 0 for stock in stocks if stock.debt_to_equity])
        
        # Top performers
        top_stocks = sorted(stocks, key=lambda x: x.ranking_score or 0, reverse=True)[:5]
        
        return jsonify({
            'total_stocks': len(stocks),
            'total_market_cap': total_market_cap,
            'average_pe_ratio': round(avg_pe_ratio, 2),
            'average_roe': round(avg_roe, 2),
            'average_debt_to_equity': round(avg_debt_to_equity, 2),
            'top_performers': [{
                'symbol': stock.symbol,
                'company_name': stock.company_name,
                'ranking_score': stock.ranking_score,
                'current_price': stock.current_price
            } for stock in top_stocks]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
