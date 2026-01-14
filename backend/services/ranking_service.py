import numpy as np
from typing import Dict, List, Tuple

class RankingService:
    def __init__(self):
        self.weights = {
            'valuation': 0.25,
            'financial_health': 0.25,
            'profitability': 0.25,
            'growth': 0.25
        }
        
        self.metrics_config = {
            'valuation': {
                'pe_ratio': {'weight': 0.4, 'optimal': 15, 'max': 50, 'min': 0, 'direction': 'lower'},
                'pb_ratio': {'weight': 0.3, 'optimal': 1.5, 'max': 5, 'min': 0, 'direction': 'lower'},
                'ps_ratio': {'weight': 0.3, 'optimal': 2, 'max': 10, 'min': 0, 'direction': 'lower'}
            },
            'financial_health': {
                'debt_to_equity': {'weight': 0.4, 'optimal': 30, 'max': 100, 'min': 0, 'direction': 'lower'},
                'current_ratio': {'weight': 0.3, 'optimal': 2, 'max': 5, 'min': 0, 'direction': 'higher'},
                'quick_ratio': {'weight': 0.3, 'optimal': 1.5, 'max': 3, 'min': 0, 'direction': 'higher'}
            },
            'profitability': {
                'roe': {'weight': 0.4, 'optimal': 20, 'max': 50, 'min': -50, 'direction': 'higher'},
                'roa': {'weight': 0.3, 'optimal': 8, 'max': 20, 'min': -20, 'direction': 'higher'},
                'net_margin': {'weight': 0.3, 'optimal': 15, 'max': 40, 'min': -40, 'direction': 'higher'}
            },
            'growth': {
                'revenue_growth': {'weight': 0.5, 'optimal': 15, 'max': 50, 'min': -50, 'direction': 'higher'},
                'earnings_growth': {'weight': 0.5, 'optimal': 15, 'max': 50, 'min': -50, 'direction': 'higher'}
            }
        }
    
    def calculate_ranking_score(self, fundamentals: Dict) -> float:
        """Calculate overall ranking score based on fundamental metrics"""
        try:
            if not fundamentals:
                return 0.0
            
            category_scores = {}
            
            # Calculate scores for each category
            for category, metrics in self.metrics_config.items():
                category_score = self._calculate_category_score(fundamentals, metrics)
                category_scores[category] = category_score
            
            # Calculate weighted overall score
            overall_score = sum(
                category_scores[category] * self.weights[category]
                for category in self.weights.keys()
                if category in category_scores
            )
            
            return round(overall_score, 2)
            
        except Exception as e:
            print(f"Error calculating ranking score: {e}")
            return 0.0
    
    def _calculate_category_score(self, fundamentals: Dict, metrics_config: Dict) -> float:
        """Calculate score for a specific category of metrics"""
        try:
            category_score = 0.0
            total_weight = 0.0
            
            for metric, config in metrics_config.items():
                if metric in fundamentals and fundamentals[metric] is not None:
                    metric_value = fundamentals[metric]
                    metric_score = self._calculate_metric_score(metric_value, config)
                    category_score += metric_score * config['weight']
                    total_weight += config['weight']
            
            # Normalize by total weight
            if total_weight > 0:
                return category_score / total_weight
            else:
                return 0.0
                
        except Exception as e:
            print(f"Error calculating category score: {e}")
            return 0.0
    
    def _calculate_metric_score(self, value: float, config: Dict) -> float:
        """Calculate score for a single metric"""
        try:
            if value is None or np.isnan(value):
                return 0.0
            
            optimal = config['optimal']
            max_val = config['max']
            min_val = config['min']
            direction = config['direction']
            
            # Handle edge cases
            if value < min_val:
                value = min_val
            elif value > max_val:
                value = max_val
            
            # Calculate score based on direction
            if direction == 'higher':
                # Higher is better (e.g., ROE, growth rates)
                if value >= optimal:
                    score = 100.0
                else:
                    score = (value - min_val) / (optimal - min_val) * 100
            else:
                # Lower is better (e.g., P/E ratio, debt ratios)
                if value <= optimal:
                    score = 100.0
                else:
                    score = (max_val - value) / (max_val - optimal) * 100
            
            return max(0.0, min(100.0, score))
            
        except Exception as e:
            print(f"Error calculating metric score: {e}")
            return 0.0
    
    def get_ranking_breakdown(self, fundamentals: Dict) -> Dict:
        """Get detailed breakdown of ranking scores by category"""
        try:
            breakdown = {}
            
            for category, metrics in self.metrics_config.items():
                category_data = {
                    'score': 0.0,
                    'metrics': {}
                }
                
                category_score = 0.0
                total_weight = 0.0
                
                for metric, config in metrics.items():
                    if metric in fundamentals and fundamentals[metric] is not None:
                        metric_value = fundamentals[metric]
                        metric_score = self._calculate_metric_score(metric_value, config)
                        
                        category_data['metrics'][metric] = {
                            'value': metric_value,
                            'score': metric_score,
                            'weight': config['weight'],
                            'optimal': config['optimal'],
                            'direction': config['direction']
                        }
                        
                        category_score += metric_score * config['weight']
                        total_weight += config['weight']
                
                if total_weight > 0:
                    category_data['score'] = round(category_score / total_weight, 2)
                
                breakdown[category] = category_data
            
            return breakdown
            
        except Exception as e:
            print(f"Error getting ranking breakdown: {e}")
            return {}
    
    def get_stock_rankings(self, stocks_data: List[Dict]) -> List[Dict]:
        """Rank stocks based on their fundamental scores"""
        try:
            # Calculate scores for all stocks
            for stock in stocks_data:
                if 'fundamentals' in stock:
                    stock['ranking_score'] = self.calculate_ranking_score(stock['fundamentals'])
                else:
                    stock['ranking_score'] = 0.0
            
            # Sort by ranking score (descending)
            ranked_stocks = sorted(stocks_data, key=lambda x: x.get('ranking_score', 0), reverse=True)
            
            # Add rank position
            for i, stock in enumerate(ranked_stocks):
                stock['rank'] = i + 1
            
            return ranked_stocks
            
        except Exception as e:
            print(f"Error getting stock rankings: {e}")
            return []
    
    def get_ranking_insights(self, fundamentals: Dict) -> Dict:
        """Get insights about the ranking and suggestions for improvement"""
        try:
            breakdown = self.get_ranking_breakdown(fundamentals)
            insights = {
                'overall_score': self.calculate_ranking_score(fundamentals),
                'strengths': [],
                'weaknesses': [],
                'suggestions': []
            }
            
            # Analyze each category
            for category, data in breakdown.items():
                category_score = data['score']
                
                if category_score >= 80:
                    insights['strengths'].append(f"Strong {category.replace('_', ' ').title()}")
                elif category_score <= 40:
                    insights['weaknesses'].append(f"Weak {category.replace('_', ' ').title()}")
                    
                    # Add specific suggestions
                    for metric, metric_data in data['metrics'].items():
                        if metric_data['score'] < 50:
                            insights['suggestions'].append(
                                self._get_improvement_suggestion(metric, metric_data)
                            )
            
            # Add overall assessment
            overall_score = insights['overall_score']
            if overall_score >= 80:
                insights['assessment'] = "Excellent fundamentals"
            elif overall_score >= 60:
                insights['assessment'] = "Good fundamentals"
            elif overall_score >= 40:
                insights['assessment'] = "Average fundamentals"
            else:
                insights['assessment'] = "Poor fundamentals"
            
            return insights
            
        except Exception as e:
            print(f"Error getting ranking insights: {e}")
            return {}
    
    def _get_improvement_suggestion(self, metric: str, metric_data: Dict) -> str:
        """Get specific improvement suggestion for a metric"""
        suggestions = {
            'pe_ratio': "Consider if the P/E ratio is justified by growth prospects",
            'pb_ratio': "Evaluate if the P/B ratio reflects the company's asset quality",
            'debt_to_equity': "Consider reducing debt levels to improve financial stability",
            'current_ratio': "Improve working capital management to increase current ratio",
            'roe': "Focus on improving profitability and efficient use of equity",
            'roa': "Enhance operational efficiency and asset utilization",
            'revenue_growth': "Develop strategies to increase revenue growth",
            'earnings_growth': "Focus on improving earnings growth through cost management"
        }
        
        return suggestions.get(metric, f"Improve {metric.replace('_', ' ')}")
    
    def compare_stocks(self, stock1_fundamentals: Dict, stock2_fundamentals: Dict) -> Dict:
        """Compare two stocks based on their fundamentals"""
        try:
            comparison = {
                'stock1_score': self.calculate_ranking_score(stock1_fundamentals),
                'stock2_score': self.calculate_ranking_score(stock2_fundamentals),
                'category_comparison': {},
                'winner': None
            }
            
            # Compare by category
            for category in self.metrics_config.keys():
                score1 = self._calculate_category_score(stock1_fundamentals, self.metrics_config[category])
                score2 = self._calculate_category_score(stock2_fundamentals, self.metrics_config[category])
                
                comparison['category_comparison'][category] = {
                    'stock1_score': round(score1, 2),
                    'stock2_score': round(score2, 2),
                    'difference': round(score1 - score2, 2),
                    'winner': 'stock1' if score1 > score2 else 'stock2' if score2 > score1 else 'tie'
                }
            
            # Determine overall winner
            if comparison['stock1_score'] > comparison['stock2_score']:
                comparison['winner'] = 'stock1'
            elif comparison['stock2_score'] > comparison['stock1_score']:
                comparison['winner'] = 'stock2'
            else:
                comparison['winner'] = 'tie'
            
            return comparison
            
        except Exception as e:
            print(f"Error comparing stocks: {e}")
            return {}
