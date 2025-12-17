print("=== Circular Curse Breaking ===")

# Testing ingredient validation
from alchemy.grimoire import validate_ingredients, record_spell

print("Testing ingredient validation:")
print(validate_ingredients("fire air"))          # VALID
print(validate_ingredients("dragon scales"))    # INVALID

# Testing spell recording with validation
print("Testing spell recording with validation:")
print(record_spell("Fireball", "fire air"))     # Recorded
print(record_spell("Dark Magic", "shadow"))    # Rejected

# Demonstrate late import technique
def test_late_import():
    from alchemy.grimoire.spellbook import record_spell
    print("Testing late import technique:")
    print(record_spell("Lightning", "air"))     # Recorded
    print("Circular dependency curse avoided using late imports!")

test_late_import()
print("All spells processed safely!")
