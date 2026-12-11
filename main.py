"""
Module for generating the Baccarat Rouge 540 inspired home recipe entry.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY_TEXT = """Baccarat Rouge 540 Home Blend

Materials (Perfumery Suppliers like Perfumer Apprentice):
Saffron EO, Jasmine Sambac Absolute, Amberwood, Ambergris Accord, Fir Balsam Absolute, Cedarwood Atlas, Ethyl Maltol (Sugar Cane note), Ambroxan, Oakmoss Absolute, Perfumers Alcohol.

Proportions (10ml Batch at 20% Concentration):
Base (Blend first): Ambroxan 12 drops, Oakmoss 4 drops, Fir Balsam 6 drops, Cedarwood 8 drops, Ethyl Maltol (Sugar Cane) 10 drops.
Heart: Amberwood 15 drops, Ambergris 10 drops.
Top: Saffron 8 drops, Jasmine 5 drops.
Total aromatic concentrates: 78 drops (approx 2ml).
Carrier: Perfumers Alcohol 8ml.

Blending & Aging:
Combine base components in glass vial, swirl gently. Add heart, then top notes. Slowly pour perfumers alcohol. Seal tightly and agitate. Macerate in a dark, cool drawer for 4 weeks, shaking bi-weekly.

Application & Storage:
Spray on pulse points. Store away from direct sunlight and heat to preserve integrity."""


def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Entry length {len(ENTRY_TEXT)} out of bounds (1-{MAX_CHARS})"
    
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry_file = output_dir / 'entry.txt'
    entry_file.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_file.chmod(0o644)
    
    print(f"Entry length: {len(ENTRY_TEXT)}")


if __name__ == '__main__':
    main()
