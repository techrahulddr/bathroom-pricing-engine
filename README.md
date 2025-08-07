# Donizo Bathroom Pricing Engine

This project implements a smart pricing engine for generating structured renovation quotes from messy voice transcripts, as per the Donizo Founding Data Engineer Test Case 1.

## Objective
Transform a transcript (e.g., "Client wants to renovate a small 4m² bathroom...") into a professional JSON quote with labor, materials, VAT, margins, and a confidence score, using modular Python logic.

## How to Run
1. **Prerequisites**: Python 3.8+, `pip install -r requirements.txt` (no external dependencies required for now).
2. **Run the script**:
   ```bash
   python pricing_engine.py
   

python -m unittest tests/test_logic.py