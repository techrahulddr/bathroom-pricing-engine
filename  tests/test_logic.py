import unittest
from pricing_engine import parse_transcript, calculate_quote
from pricing_logic.material_db import get_material_costs
from pricing_logic.labor_calc import calculate_labor
from pricing_logic.vat_rules import get_vat_rate

class TestPricingEngine(unittest.TestCase):
    def setUp(self):
        self.transcript = ("Client wants to renovate a small 4m² bathroom. They’ll remove the old tiles, "
                          "redo the plumbing for the shower, replace the toilet, install a vanity, "
                          "repaint the walls, and lay new ceramic floor tiles. Budget-conscious. Located in Marseille.")

    def test_parse_transcript(self):
        parsed = parse_transcript(self.transcript)
        self.assertEqual(parsed['area'], 4.0)
        self.assertEqual(parsed['location'], 'Marseille')
        self.assertTrue(parsed['budget'])
        self.assertIn('Tile Removal', parsed['tasks'])

    def test_material_costs(self):
        cost = get_material_costs('Tile Removal', 4.0, True)
        self.assertEqual(cost, 81.0)  # 90% of (50 + 10*4)

    def test_labor_calc(self):
        labor = calculate_labor('Wall Painting', 4.0)
        self.assertEqual(labor['hours'], 4.0)
        self.assertEqual(labor['cost'], 140.0)

    def test_vat_rate(self):
        vat = get_vat_rate('Wall Painting', 'Marseille')
        self.assertEqual(vat, 0.055)

    def test_quote_generation(self):
        quote = calculate_quote(self.transcript)
        self.assertEqual(quote['location'], 'Marseille')
        self.assertGreater(quote['total_price_incl_vat'], 0)
        self.assertEqual(len(quote['tasks']), 6)

if __name__ == '__main__':
    unittest.main()