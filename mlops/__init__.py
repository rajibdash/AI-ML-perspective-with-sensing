"""AI/ML operations for radio sensing: models, catalog, agent and sensing service.

The package follows section 6 of ARCHITECTURE-GUIDE.md. It reuses the signal processing
in examples/, so that folder is added to the import path here.

Author: Rajib Dash
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "examples"))
