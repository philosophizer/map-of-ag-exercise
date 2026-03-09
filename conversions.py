def lbs_to_kg(lbs):
    """Converts weight from pounds to kilograms."""
    return lbs * 0.453592

def kg_to_litres(kg, density=1.03):
    """Converts milk weight (kg) to volume (litres) using density."""
    return kg / density

def lbs_to_litres(lbs):
    """Composes the weight-to-volume conversion."""
    kg = lbs_to_kg(lbs)
    return kg_to_litres(kg)

# --- Reverse Functions ---

def litres_to_kg(litres, density=1.03):
    """Converts milk volume (litres) to weight (kg)."""
    return litres * density

def kg_to_lbs(kg):
    """Converts kilograms back to pounds."""
    return kg / 0.453592

def litres_to_lbs(litres):
    """Composes the volume-to-weight conversion."""
    kg = litres_to_kg(litres)
    return kg_to_lbs(kg)

# --- Milk Solids Calculations ---

def calculate_milk_solids(yield_litres, fat_percent, protein_percent):
    """Calculates total milk solids in kg."""
    # Convert percentages (e.g., 4.0) to decimals (0.04)
    total_solids_percent = (fat_percent + protein_percent) / 100
    return yield_litres * total_solids_percent

def reverse_milk_solids(solids_kg, fat_percent, protein_percent):
    """Calculates the yield required to get a certain amount of solids."""
    total_solids_percent = (fat_percent + protein_percent) / 100
    return solids_kg / total_solids_percent

def estimate_solids_no_protein(yield_litres, fat_percent):
    """Derives solids using an average protein value of 3.1%."""
    avg_protein = 3.1
    return calculate_milk_solids(yield_litres, fat_percent, avg_protein)

# --- Working Examples ---

if __name__ == "__main__":
    # Example 1: Daily yield conversion
    daily_yield_lbs = 65.0
    yield_litres = lbs_to_litres(daily_yield_lbs)
    print(f"Yield: {daily_yield_lbs} lbs is approx {yield_litres:.2f} Litres")

    # Example 2: Milk Solids (Standard)
    # 4.2% Fat, 3.4% Protein
    solids = calculate_milk_solids(yield_litres, 4.2, 3.4)
    print(f"Milk Solids (4.2% Fat, 3.4% Protein): {solids:.2f} kg")

    # Example 3: Missing Protein Data
    solids_estimated = estimate_solids_no_protein(yield_litres, 4.2)
    print(f"Estimated Solids (4.2% Fat, 3.1% Protein avg): {solids_estimated:.2f} kg")

    # Example 4: Round Trip Check
    back_to_lbs = litres_to_lbs(yield_litres)
    print(f"Round trip check: {back_to_lbs:.1f} lbs")