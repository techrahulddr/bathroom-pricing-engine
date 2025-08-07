def calculate_labor(task, area):
    """Calculate labor cost and hours for a task."""
    labor_rates = {
        'Tile Removal': {'hours_per_m2': 1.5, 'rate_per_hour': 40},
        'Plumbing (Shower)': {'hours_fixed': 8, 'rate_per_hour': 60},
        'Toilet Replacement': {'hours_fixed': 4, 'rate_per_hour': 50},
        'Vanity Installation': {'hours_fixed': 3, 'rate_per_hour': 45},
        'Wall Painting': {'hours_per_m2': 1, 'rate_per_hour': 35},
        'Ceramic Tile Installation': {'hours_per_m2': 2, 'rate_per_hour': 50}
    }

    labor = labor_rates.get(task, {'hours_per_m2': 1, 'rate_per_hour': 40})
    hours = labor.get('hours_fixed', labor.get('hours_per_m2', 1) * area)
    cost = hours * labor['rate_per_hour']

    return {'hours': round(hours, 2), 'cost': round(cost, 2)}