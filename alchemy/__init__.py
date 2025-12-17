# alchemy/__init__.py

__version__ = "1.0.0"
__author__ = "Master Pythonicus"

# Expose only fire and water at the package level
from .elements import create_fire, create_water
