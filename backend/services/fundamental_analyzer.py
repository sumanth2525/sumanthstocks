import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class FundamentalAnalyzer:
    def __init__(self):
        self.cache = {}
        self.cache_timeout = 3600  # 1 hour
    
    def get_fundamentals(self, symbol):
        """Get comprehensive fundamental data for a stock"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            # Get financial statements
            balance_sheet = ticker.balance_sheet
            income_stmt = ticker.income_stmt
            cash_flow = ticker.cashflow
            
            fundamentals = {
                'current_price': info.get('currentPrice', 0),
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'pb_ratio': info.get('priceToBook', 0),
                'ps_ratio': info.get('priceToSalesTrailing12Months', 0),
                'ev_ebitda': info.get('enterpriseToEbitda', 0),
                'dividend_yield': info.get('dividendYield', 0) * 100 if info.get('dividendYield') else 0,
                'beta': info.get('beta', 0)
            }
            
            # Calculate additional ratios from financial statements
            if not balance_sheet.empty and not income_stmt.empty:
                fundamentals.update(self._calculate_financial_ratios(balance_sheet, income_stmt, cash_flow))
            
            # Calculate growth metrics
            if not income_stmt.empty:
                fundamentals.update(self._calculate_growth_metrics(income_stmt))
            
            return fundamentals
            
        except Exception as e:
            print(f"Error getting fundamentals for {symbol}: {e}")
            return self._get_default_fundamentals()
    
    def _calculate_financial_ratios(self, balance_sheet, income_stmt, cash_flow):
        """Calculate key financial ratios"""
        try:
            # Get most recent data
            latest_bs = balance_sheet.iloc[:, 0] if not balance_sheet.empty else pd.Series()
            latest_is = income_stmt.iloc[:, 0] if not income_stmt.empty else pd.Series()
            
            ratios = {}
            
            # Debt-to-Equity Ratio
            total_debt = latest_bs.get('Total Debt', 0)
            total_equity = latest_bs.get('Stockholder Equity', 0)
            ratios['debt_to_equity'] = (total_debt / total_equity * 100) if total_equity and total_equity != 0 else 0
            
            # Current Ratio
            current_assets = latest_bs.get('Current Assets', 0)
            current_liabilities = latest_bs.get('Current Liabilities', 0)
            ratios['current_ratio'] = current_assets / current_liabilities if current_liabilities and current_liabilities != 0 else 0
            
            # Quick Ratio
            cash = latest_bs.get('Cash', 0)
            short_term_investments = latest_bs.get('Short Term Investments', 0)
            accounts_receivable = latest_bs.get('Net Receivables', 0)
            quick_assets = cash + short_term_investments + accounts_receivable
            ratios['quick_ratio'] = quick_assets / current_liabilities if current_liabilities and current_liabilities != 0 else 0
            
            # Interest Coverage Ratio
            ebit = latest_is.get('EBIT', 0)
            interest_expense = latest_is.get('Interest Expense', 0)
            ratios['interest_coverage'] = ebit / interest_expense if interest_expense and interest_expense != 0 else 0
            
            # Return on Equity (ROE)
            net_income = latest_is.get('Net Income', 0)
            ratios['roe'] = (net_income / total_equity * 100) if total_equity and total_equity != 0 else 0
            
            # Return on Assets (ROA)
            total_assets = latest_bs.get('Total Assets', 0)
            ratios['roa'] = (net_income / total_assets * 100) if total_assets and total_assets != 0 else 0
            
            # Gross Margin
            gross_profit = latest_is.get('Gross Profit', 0)
            revenue = latest_is.get('Total Revenue', 0)
            ratios['gross_margin'] = (gross_profit / revenue * 100) if revenue and revenue != 0 else 0
            
            # Net Margin
            ratios['net_margin'] = (net_income / revenue * 100) if revenue and revenue != 0 else 0
            
            # Free Cash Flow
            if not cash_flow.empty:
                latest_cf = cash_flow.iloc[:, 0]
                operating_cash_flow = latest_cf.get('Operating Cash Flow', 0)
                capital_expenditure = latest_cf.get('Capital Expenditure', 0)
                ratios['free_cash_flow'] = operating_cash_flow - capital_expenditure if capital_expenditure else operating_cash_flow
            else:
                ratios['free_cash_flow'] = 0
            
            return ratios
            
        except Exception as e:
            print(f"Error calculating financial ratios: {e}")
            return self._get_default_ratios()
    
    def _calculate_growth_metrics(self, income_stmt):
        """Calculate growth metrics"""
        try:
            if income_stmt.shape[1] < 2:
                return self._get_default_growth_metrics()
            
            # Get current and previous year data
            current_year = income_stmt.iloc[:, 0]
            previous_year = income_stmt.iloc[:, 1]
            
            current_revenue = current_year.get('Total Revenue', 0)
            previous_revenue = previous_year.get('Total Revenue', 0)
            
            current_net_income = current_year.get('Net Income', 0)
            previous_net_income = previous_year.get('Net Income', 0)
            
            growth_metrics = {}
            
            # Revenue Growth
            if previous_revenue and previous_revenue != 0:
                growth_metrics['revenue_growth'] = ((current_revenue - previous_revenue) / previous_revenue) * 100
            else:
                growth_metrics['revenue_growth'] = 0
            
            # Earnings Growth
            if previous_net_income and previous_net_income != 0:
                growth_metrics['earnings_growth'] = ((current_net_income - previous_net_income) / previous_net_income) * 100
            else:
                growth_metrics['earnings_growth'] = 0
            
            return growth_metrics
            
        except Exception as e:
            print(f"Error calculating growth metrics: {e}")
            return self._get_default_growth_metrics()
    
    def _get_default_fundamentals(self):
        """Return default fundamental values when data is unavailable"""
        return {
            'current_price': 0,
            'market_cap': 0,
            'pe_ratio': 0,
            'pb_ratio': 0,
            'ps_ratio': 0,
            'ev_ebitda': 0,
            'dividend_yield': 0,
            'beta': 0,
            'debt_to_equity': 0,
            'current_ratio': 0,
            'quick_ratio': 0,
            'interest_coverage': 0,
            'roe': 0,
            'roa': 0,
            'gross_margin': 0,
            'net_margin': 0,
            'free_cash_flow': 0,
            'revenue_growth': 0,
            'earnings_growth': 0
        }
    
    def _get_default_ratios(self):
        """Return default ratio values"""
        return {
            'debt_to_equity': 0,
            'current_ratio': 0,
            'quick_ratio': 0,
            'interest_coverage': 0,
            'roe': 0,
            'roa': 0,
            'gross_margin': 0,
            'net_margin': 0,
            'free_cash_flow': 0
        }
    
    def _get_default_growth_metrics(self):
        """Return default growth metric values"""
        return {
            'revenue_growth': 0,
            'earnings_growth': 0
        }
    
    def analyze_fundamental_trends(self, symbol, period='1y'):
        """Analyze fundamental trends over time"""
        try:
            ticker = yf.Ticker(symbol)
            
            # Get quarterly data
            balance_sheet = ticker.balance_sheet
            income_stmt = ticker.income_stmt
            
            if balance_sheet.empty or income_stmt.empty:
                return None
            
            trends = {}
            
            # Analyze ROE trend
            if 'Stockholder Equity' in balance_sheet.index and 'Net Income' in income_stmt.index:
                roe_trend = []
                for i in range(min(4, balance_sheet.shape[1])):
                    equity = balance_sheet.loc['Stockholder Equity'].iloc[i]
                    net_income = income_stmt.loc['Net Income'].iloc[i]
                    roe = (net_income / equity * 100) if equity and equity != 0 else 0
                    roe_trend.append(roe)
                
                trends['roe_trend'] = roe_trend
                trends['roe_trend_direction'] = 'Improving' if roe_trend[0] > roe_trend[-1] else 'Declining' if roe_trend[0] < roe_trend[-1] else 'Stable'
            
            # Analyze debt trend
            if 'Total Debt' in balance_sheet.index:
                debt_trend = []
                for i in range(min(4, balance_sheet.shape[1])):
                    debt = balance_sheet.loc['Total Debt'].iloc[i]
                    equity = balance_sheet.loc['Stockholder Equity'].iloc[i]
                    debt_ratio = (debt / equity * 100) if equity and equity != 0 else 0
                    debt_trend.append(debt_ratio)
                
                trends['debt_trend'] = debt_trend
                trends['debt_trend_direction'] = 'Improving' if debt_trend[0] < debt_trend[-1] else 'Declining' if debt_trend[0] > debt_trend[-1] else 'Stable'
            
            return trends
            
        except Exception as e:
            print(f"Error analyzing fundamental trends for {symbol}: {e}")
            return None
    
    def get_fundamental_score(self, fundamentals):
        """Calculate a composite fundamental score"""
        try:
            score = 0
            max_score = 100
            
            # Valuation metrics (25 points)
            if fundamentals.get('pe_ratio', 0) > 0 and fundamentals.get('pe_ratio', 0) < 25:
                score += 10
            if fundamentals.get('pb_ratio', 0) > 0 and fundamentals.get('pb_ratio', 0) < 3:
                score += 10
            if fundamentals.get('ps_ratio', 0) > 0 and fundamentals.get('ps_ratio', 0) < 5:
                score += 5
            
            # Financial health (25 points)
            if fundamentals.get('debt_to_equity', 0) < 50:
                score += 10
            if fundamentals.get('current_ratio', 0) > 1.5:
                score += 10
            if fundamentals.get('quick_ratio', 0) > 1:
                score += 5
            
            # Profitability (25 points)
            if fundamentals.get('roe', 0) > 15:
                score += 10
            if fundamentals.get('roa', 0) > 5:
                score += 10
            if fundamentals.get('net_margin', 0) > 10:
                score += 5
            
            # Growth (25 points)
            if fundamentals.get('revenue_growth', 0) > 10:
                score += 10
            if fundamentals.get('earnings_growth', 0) > 10:
                score += 10
            if fundamentals.get('free_cash_flow', 0) > 0:
                score += 5
            
            return min(score, max_score)
            
        except Exception as e:
            print(f"Error calculating fundamental score: {e}")
            return 0
