import json
import re
from pricing_logic.material_db import get_material_costs
from pricing_logic.labor_calc import calculate_labor
from pricing_logic.vat_rules import get_vat_rate
from datetime import datetime

def parse_transcript(transcript):
    """Parse messy transcript into structured data."""
    tasks = []
    area_match = re.search(r'(\d+\.?\d*m²)', transcript)
    area = float(area_match.group(1).replace('m²', '')) if area_match else 5.0
    location = 'Marseille' if 'Marseille' in transcript else 'Unknown'
    budget = 'budget-conscious' in transcript.lower()

    # Identify tasks from transcript
    task_keywords = {
        'remove_tiles': 'Tile Removal',
        'redo_plumbing': 'Plumbing (Shower)',
        'replace_toilet': 'Toilet Replacement',
        'install_vanity': 'Vanity Installation',
        'repaint_walls': 'Wall Painting',
        'lay_tiles': 'Ceramic Tile Installation'
    }
    for keyword, task_name in task_keywords.items():
        if keyword.replace('_', ' ') in transcript.lower():
            tasks.append(task_name)

    return {'area': area, 'location': location, 'budget': budget, 'tasks': tasks}

def calculate_quote(transcript):
    """Generate structured quote from transcript."""
    parsed_data = parse_transcript(transcript)
    tasks = parsed_data['tasks']
    location = parsed_data['location']
    area = parsed_data['area']

    # Apply margin (20% for budget-conscious, 30% otherwise)
    margin = 0.2 if parsed_data['budget'] else 0.3

    quote = {
        'quote_id': f"Q-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        'project_type': 'Bathroom Renovation',
        'location': location,
        'area_m2': area,
        'tasks': [],
        'total_price_excl_vat': 0,
        'total_price_incl_vat': 0,
        'confidence_score': 0.9  # Default confidence
    }

    total_labor_cost = 0
    total_material_cost = 0
    total_duration = 0
    confidence_scores = []

    for task in tasks:
        material_cost = get_material_costs(task, area, parsed_data['budget'])
        labor = calculate_labor(task, area)
        vat_rate = get_vat_rate(task, location)

        task_total = (material_cost + labor['cost']) * (1 + margin)

        task_entry = {
            'task': task,
            'material_cost': round(material_cost, 2),
            'labor_cost': round(labor['cost'], 2),
            'labor_hours': labor['hours'],
            'vat_rate': vat_rate,
            'total_price': round(task_total * (1 + vat_rate), 2),
            'margin_applied': margin
        }
        quote['tasks'].append(task_entry)
        total_labor_cost += labor['cost']
        total_material_cost += material_cost
        total_duration += labor['hours']
        confidence_scores.append(0.95 if material_cost > 0 else 0.8)  # Lower confidence if materials uncertain

    quote['total_price_excl_vat'] = round((total_labor_cost + total_material_cost) * (1 + margin), 2)
    quote['total_price_incl_vat'] = round(sum(task['total_price'] for task in quote['tasks']), 2)
    quote['estimated_duration_hours'] = total_duration
    quote['confidence_score'] = round(min(confidence_scores) if confidence_scores else 0.9, 2)

    # Flag suspicious inputs
    if area < 2 or len(tasks) == 0:
        quote['confidence_score'] = min(quote['confidence_score'], 0.7)
        quote['warnings'] = ['Suspicious input: Small area or no tasks detected']

    return quote

def save_quote(quote, output_path='output/sample_quote.json'):
    """Save quote to JSON file."""
    with open(output_path, 'w') as f:
        json.dump(quote, f, indent=2)

if __name__ == "__main__":
    transcript = ("Client wants to renovate a small 4m² bathroom. They’ll remove the old tiles, "
                  "redo the plumbing for the shower, replace the toilet, install a vanity, "
                  "repaint the walls, and lay new ceramic floor tiles. Budget-conscious. Located in Marseille.")
    quote = calculate_quote(transcript)
    save_quote(quote)
    print("Quote generated and saved to output/sample_quote.json")
