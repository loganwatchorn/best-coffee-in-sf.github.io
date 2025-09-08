#!/usr/bin/env python3
"""
Script to generate index.html with coffee shop rankings.
"""

import csv
from typing import Tuple, List, Dict
from collections import defaultdict
from datetime import datetime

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

def generate_html():
    """Generate the HTML output file with coffee shop rankings."""
    
    # Get the rankings
    rankings = rank_cafes()
    
    # Generate HTML content
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Best Coffee in San Francisco</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            background: #3E2723;
            min-height: 100vh;
            color: #F5F5DC;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: transparent;
        }}
        .header {{
            background: transparent;
            color: #F5F5DC;
            padding: 40px 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
            letter-spacing: -1px;
        }}
        .description {{
            margin: 20px 0 0 0;
            font-size: 1.1em;
            opacity: 0.9;
            font-weight: 300;
        }}
        .subtitle {{
            margin: 10px 0 0 0;
            font-size: 1em;
            opacity: 0.8;
            font-weight: 300;
        }}
        .content {{
            padding: 20px 30px 40px 30px;
            background: transparent;
            display: flex;
            justify-content: center;
            max-width: 1000px;
            margin: 0 auto;
        }}
        .rankings-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
        }}
        .elo-link {{
            color: #D2B48C;
            text-decoration: none;
        }}
        .elo-link:hover {{
            text-decoration: underline;
        }}
        @media (min-width: 768px) {{
            /* No specific overrides needed, global rules apply */
        }}
        @media (max-width: 767px) {{
            .content {{
                flex-direction: column;
                max-width: 95%;
            }}
        }}
        .cafe-clickable {{
            cursor: pointer;
            transition: opacity 0.2s;
        }}
        .cafe-clickable:hover {{
            opacity: 0.8;
        }}
        .modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.5);
        }}
        .modal-content {{
            background-color: #3E2723;
            margin: 15% auto;
            padding: 20px;
            border: 1px solid #D2B48C;
            width: 80%;
            max-width: 600px;
            border-radius: 8px;
        }}
        .close {{
            color: #D2B48C;
            float: right;
            font-size: 28px;
            font-weight: bold;
            cursor: pointer;
        }}
        .close:hover {{
            opacity: 0.8;
        }}
        .comparison-list {{
            margin-top: 20px;
        }}
        .comparison-item {{
            padding: 10px;
            border-bottom: 1px solid rgba(245, 245, 220, 0.2);
        }}
        .comparison-item:last-child {{
            border-bottom: none;
        }}
        .rankings-table th {{
            background: transparent;
            color: #F5F5DC;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            border-bottom: 1px solid rgba(245, 245, 220, 0.3);
        }}
        .rankings-table th:last-child {{
            text-align: right;
        }}
        .rankings-table td {{
            padding: 15px;
            border-bottom: 1px solid rgba(245, 245, 220, 0.2);
            background: transparent;
        }}
        .rankings-table tr:hover {{
            background: transparent;
        }}
        .rank {{
            font-weight: bold;
            color: #F5F5DC;
            white-space: nowrap;
        }}
        .cafe-name {{
            font-weight: 500;
            color: #F5F5DC;
            white-space: nowrap;
        }}
        .rating {{
            text-align: right;
            font-family: 'Monaco', 'Menlo', monospace;
            color: #D2B48C;
            white-space: nowrap;
        }}
        .no-data {{
            text-align: center;
            color: #D2B48C;
            font-style: italic;
            padding: 40px;
        }}
        .footer {{
            background: transparent;
            padding: 20px 30px;
            text-align: center;
            color: #F5F5DC;
            font-size: 0.9em;
        }}
        .last-updated {{
            margin-top: 10px;
            font-size: 0.8em;
            color: #999;
            opacity: 0.7;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Best Coffee in San Francisco</h1>
            <p class="subtitle">As ranked by Logan Watchorn</p>
        </div>
        
        <div class="content">
            {generate_rankings_table(rankings)}
        </div>
        
        <div class="footer">
            <p class="last-updated">Last updated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
        </div>
    </div>
    
    <!-- Modal for cafe comparison history -->
    <div id="cafeModal" class="modal">
        <div class="modal-content">
            <span class="close" onclick="closeModal()">&times;</span>
            <h2 id="modalTitle">Cafe Comparison History</h2>
            <div id="modalContent" class="comparison-list"></div>
        </div>
    </div>
    
    <script>
        function showCafeHistory(cafeName) {{
            const modal = document.getElementById('cafeModal');
            const modalTitle = document.getElementById('modalTitle');
            const modalContent = document.getElementById('modalContent');
            
            modalTitle.textContent = `${{cafeName}} - Comparison History`;
            
            // Fetch comparison data for this cafe
            fetch('comparisons.csv')
                .then(response => response.text())
                .then(data => {{
                    const lines = data.split('\\n');
                    const headers = lines[0].split(',');
                    const comparisons = [];
                    
                    for (let i = 1; i < lines.length; i++) {{
                        if (lines[i].trim()) {{
                            const row = lines[i].split(',');
                            const comparison = {{
                                date: row[0],
                                cafe_1: row[1],
                                cafe_2: row[2],
                                winner: row[3]
                            }};
                            
                            if (comparison.cafe_1 === cafeName || comparison.cafe_2 === cafeName) {{
                                comparisons.push(comparison);
                            }}
                        }}
                    }}
                    
                    if (comparisons.length === 0) {{
                        modalContent.innerHTML = '<p>No comparisons found for this cafe.</p>';
                    }} else {{
                        let html = '';
                        comparisons.forEach(comp => {{
                            const opponent = comp.cafe_1 === cafeName ? comp.cafe_2 : comp.cafe_1;
                            const won = (comp.cafe_1 === cafeName && comp.winner === '1') || 
                                       (comp.cafe_2 === cafeName && comp.winner === '2');
                            const result = won ? 'Won' : 'Lost';
                            const resultClass = won ? 'color: #90EE90;' : 'color: #FFB6C1;';
                            
                            html += `
                                <div class="comparison-item">
                                    <strong>${{comp.date}}</strong> - vs ${{opponent}} 
                                    <span style="${{resultClass}}">(${{result}})</span>
                                </div>
                            `;
                        }});
                        modalContent.innerHTML = html;
                    }}
                }})
                .catch(error => {{
                    modalContent.innerHTML = '<p>Error loading comparison data.</p>';
                }});
            
            modal.style.display = 'block';
        }}
        
        function closeModal() {{
            document.getElementById('cafeModal').style.display = 'none';
        }}
        
        // Close modal when clicking outside of it
        window.onclick = function(event) {{
            const modal = document.getElementById('cafeModal');
            if (event.target === modal) {{
                modal.style.display = 'none';
            }}
        }}
    </script>
</body>
</html>"""
    
    return html_content

def generate_rankings_table(rankings):
    """Generate the HTML table for rankings."""
    if not rankings:
        return '<div class="no-data">No coffee shop comparisons yet. Add some data to comparisons.csv to see rankings!</div>'
    
    table_html = """
    <table class="rankings-table">
        <thead>
            <tr>
                <th>Rank</th>
                <th>Cafe</th>
                <th><a href="https://en.wikipedia.org/wiki/Elo_rating_system" target="_blank" class="elo-link">ELO Rating</a></th>
            </tr>
        </thead>
        <tbody>
    """
    
    for i, (rating, cafe) in enumerate(rankings, 1):
        table_html += f"""
            <tr>
                <td class="rank">#{i}</td>
                <td class="cafe-name cafe-clickable" onclick="showCafeHistory('{cafe}')">{cafe}</td>
                <td class="rating">{rating:.1f}</td>
            </tr>
        """
    
    table_html += """
        </tbody>
    </table>
    """
    
    return table_html

def main():
    """Main function to generate and write the HTML file."""
    try:
        html_content = generate_html()
        
        with open('./index.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("✅ Successfully generated ./index.html")
        print(f"📊 Found {len(rank_cafes())} coffee shops in rankings")
        
    except Exception as e:
        print(f"❌ Error generating HTML: {e}")

if __name__ == "__main__":
    main()
