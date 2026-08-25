from calculations.concentration import calculate_molarity

def test_molarity():
    result = calculate_molarity(moles_solute=2.5, volume_solution_liters=0.5)
    assert result == 5.0, "Error: Result calculation is wrong!"

    print("Concentration test passed successfully!")

test_molarity()

