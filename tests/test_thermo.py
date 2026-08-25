from calculations.thermodynamics import calculate_ideal_gas_pressure

def test_gas_pressure_kelvin():
    pressure = calculate_ideal_gas_pressure(moles=1.0, temperature=300, volume=10.0, temp_unit="K")
    assert pressure == 249.42, "Error: Pressure calculation is wrong!"

    print("Thermodynamics test passed successfully!")


test_gas_pressure_kelvin()