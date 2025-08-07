def get_vat_rate(task, location):
    """Determine VAT rate based on task and location."""
    # Example VAT rules (France, simplified)
    standard_vat = 0.20  # 20% standard VAT
    reduced_vat = 0.055  # 5.5% for renovation work

    # Renovation tasks typically qualify for reduced VAT in France
    renovation_tasks = [
        'Tile Removal', 'Plumbing (Shower)', 'Toilet Replacement',
        'Vanity Installation', 'Wall Painting', 'Ceramic Tile Installation'
    ]

    # City-based variation: Paris has slightly higher effective VAT due to compliance costs
    if location == 'Paris':
        return standard_vat
    elif task in renovation_tasks:
        return reduced_vat
    return standard_vat