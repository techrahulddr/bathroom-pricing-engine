import json
import os

def load_materials_db():
    """Load materials data from JSON file."""
    with open('data/materials.json', 'r') as f:
        return json.load(f)

def get_material_costs(task, area, budget_conscious):
    """Calculate material costs for a task, adjusting for city and budget."""
    materials_db = load_materials_db()
    task_materials = materials_db.get(task, {})
    if not task_materials:
        return 0  # Fallback if task not found

    base_cost = task_materials['base_cost']
    cost_per_m2 = task_materials.get('cost_per_m2', 0)
    total_cost = base_cost + (cost_per_m2 * area)

    # Adjust for budget-conscious clients (10% discount)
    if budget_conscious:
        total_cost *= 0.9

    return total_cost