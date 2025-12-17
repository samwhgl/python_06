# ft_sacred_scroll.py

import alchemy

print("=== Sacred Scroll Mastery ===")
print("Testing direct module access:")

try:
    print(f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}")
    print(f"alchemy.elements.create_water(): {alchemy.elements.create_water()}")
    print(f"alchemy.elements.create_earth(): {alchemy.elements.create_earth()}")
    print(f"alchemy.elements.create_air(): {alchemy.elements.create_air()}")
except AttributeError as e:
    print(f"Error accessing elements: {e}")

print("\nTesting package-level access (controlled by __init__.py):")

for spell in ["create_fire", "create_water", "create_earth", "create_air"]:
    try:
        func = getattr(alchemy, spell)
        print(f"alchemy.{spell}(): {func()}")
    except AttributeError:
        print(f"alchemy.{spell}(): AttributeError - not exposed")

print("\nPackage metadata:")
print(f"Version: {alchemy.__version__}")
print(f"Author: {alchemy.__author__}")
