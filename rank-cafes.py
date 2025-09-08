import csv
from typing import Tuple, List, Dict
from collections import defaultdict
import math

def rank_cafes() -> Tuple[Tuple[float, str], ...]:
    """
    Reads from comparisons.csv and returns an ordered ranking of each cafe using ELO rating system.
    
    Returns:
        Tuple of tuples containing (ELO_rating, cafe_name) sorted by rating (highest first)
    """
    # Initialize ELO ratings for all cafes (starting at 1500)
    elo_ratings = defaultdict(lambda: 1500.0)
    
    # Read comparisons from CSV
    try:
        with open('comparisons.csv', 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if not row['cafe_1'] or not row['cafe_2'] or not row['winner']:
                    continue
                    
                cafe_1 = row['cafe_1'].strip()
                cafe_2 = row['cafe_2'].strip()
                winner = int(row['winner'])
                
                # Get current ratings
                rating_1 = elo_ratings[cafe_1]
                rating_2 = elo_ratings[cafe_2]
                
                # Calculate expected scores
                expected_1 = 1 / (1 + 10 ** ((rating_2 - rating_1) / 400))
                expected_2 = 1 / (1 + 10 ** ((rating_1 - rating_2) / 400))
                
                # Determine actual scores
                if winner == 1:
                    actual_1, actual_2 = 1.0, 0.0
                elif winner == 2:
                    actual_1, actual_2 = 0.0, 1.0
                else:
                    # Invalid winner value, skip this comparison
                    continue
                
                # Update ratings (K-factor of 32, commonly used in chess)
                k_factor = 32
                elo_ratings[cafe_1] = rating_1 + k_factor * (actual_1 - expected_1)
                elo_ratings[cafe_2] = rating_2 + k_factor * (actual_2 - expected_2)
    
    except FileNotFoundError:
        print("comparisons.csv not found. Returning empty ranking.")
        return tuple()
    except Exception as e:
        print(f"Error reading comparisons.csv: {e}")
        return tuple()
    
    # Sort cafes by ELO rating (highest first)
    sorted_cafes = sorted(elo_ratings.items(), key=lambda x: x[1], reverse=True)
    
    # Return as tuple of tuples
    return tuple((rating, cafe) for cafe, rating in sorted_cafes)

if __name__ == "__main__":
    # Test the function
    rankings = rank_cafes()
    print("Coffee Shop Rankings (ELO Rating):")
    print("-" * 40)
    for i, (rating, cafe) in enumerate(rankings, 1):
        print(f"{i:2d}. {cafe:<30} {rating:.1f}")
