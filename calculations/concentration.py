def calculate_molarity(moles_solute: float, volume_solution_liters: float) -> float:
    """Calculate molarity (mol/L)."""
    if volume_solution_liters <= 0:
        raise ValueError("The volume of the solution must be greater than zero.")
    return moles_solute / volume_solution_liters


def calculate_mass_fraction(mass_solute: float, total_mass: float) -> float:
    """Calculate mass fraction (dimensionless)."""

    if total_mass <= 0:
        raise ValueError("The total mass of the solution must be greater than zero.")

    return mass_solute / total_mass