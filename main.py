from calculations.concentration import calculate_molarity, calculate_mass_fraction
from calculations.thermodynamics import calculate_ideal_gas_pressure


try:
    moles = 2.5
    volume = 0.5
    molarity = calculate_molarity(moles, volume)
    print(f"The calculated molarity is {molarity} mol/L")


    mass_s = 15.0
    mass_t = 100.0
    mass_frac = calculate_mass_fraction(mass_s, mass_t)
    print(f"The calculated mass fraction is {mass_frac}")

    pressure = calculate_ideal_gas_pressure(moles=2.0, temperature=68, volume=10.0, temp_unit="F")
    print(f"The calculated pressure is {pressure} Pa")



except ValueError as error_message:
    print(f"Input Error: {error_message}")