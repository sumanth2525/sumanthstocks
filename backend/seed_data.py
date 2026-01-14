#!/usr/bin/env python3
"""
Data seeding script for SumanthStocks
Populates the database with sample stock data for testing
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db, Stock
from services.fundamental_analyzer import FundamentalAnalyzer
from services.ranking_service import RankingService
import yfinance as yf

def seed_sample_stocks():
    """Seed the database with sample stock data"""
    
    # Sample stocks to add
    sample_stocks = [
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'NFLX',
        'JPM', 'JNJ', 'V', 'PG', 'UNH', 'HD', 'MA', 'DIS', 'PYPL', 'BAC',
        'ADBE', 'CRM', 'INTC', 'VZ', 'CMCSA', 'PFE', 'ABT', 'TMO', 'COST',
        'WMT', 'MRK', 'PEP', 'KO', 'AVGO', 'TXN', 'QCOM', 'HON', 'IBM'
    ]
    
    fundamental_analyzer = FundamentalAnalyzer()
    ranking_service = RankingService()
    
    print("Starting data seeding...")
    
    with app.app_context():
        # Clear existing data
        db.session.query(Stock).delete()
        db.session.commit()
        print("Cleared existing data")
        
        for i, symbol in enumerate(sample_stocks, 1):
            try:
                print(f"Processing {symbol} ({i}/{len(sample_stocks)})")
                
                # Get stock info from Yahoo Finance
                ticker = yf.Ticker(symbol)
                info = ticker.info
                
                # Get fundamental data
                fundamentals = fundamental_analyzer.get_fundamentals(symbol)
                
                # Calculate ranking score
                ranking_score = ranking_service.calculate_ranking_score(fundamentals)
                
                # Create stock record
                stock = Stock(
                    symbol=symbol,
                    company_name=info.get('longName', ''),
                    sector=info.get('sector', ''),
                    industry=info.get('industry', ''),
                    current_price=fundamentals.get('current_price', 0),
                    market_cap=fundamentals.get('market_cap', 0),
                    pe_ratio=fundamentals.get('pe_ratio', 0),
                    pb_ratio=fundamentals.get('pb_ratio', 0),
                    debt_to_equity=fundamentals.get('debt_to_equity', 0),
                    roe=fundamentals.get('roe', 0),
                    roa=fundamentals.get('roa', 0),
                    current_ratio=fundamentals.get('current_ratio', 0),
                    quick_ratio=fundamentals.get('quick_ratio', 0),
                    gross_margin=fundamentals.get('gross_margin', 0),
                    net_margin=fundamentals.get('net_margin', 0),
                    revenue_growth=fundamentals.get('revenue_growth', 0),
                    earnings_growth=fundamentals.get('earnings_growth', 0),
                    free_cash_flow=fundamentals.get('free_cash_flow', 0),
                    ranking_score=ranking_score
                )
                
                db.session.add(stock)
                print(f"✓ Added {symbol} with ranking score: {ranking_score:.2f}")
                
            except Exception as e:
                print(f"✗ Error processing {symbol}: {e}")
                continue
        
        # Commit all changes
        db.session.commit()
        print(f"\nData seeding completed! Added {len(sample_stocks)} stocks to the database.")

if __name__ == '__main__':
    seed_sample_stocks()
