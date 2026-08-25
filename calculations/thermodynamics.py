def calculate_ideal_gas_pressure(moles: float, temperature: float, volume: float, temp_unit: str = "K", r_constant: float = 8.314) -> float:
    """Calculate the pressure of an ideal gas."""

    if temp_unit == "C":
        temperature = temperature + 273.15
    elif temp_unit == "F":
        temperature = (temperature - 32) * (5 / 9) + 273.15





    if volume <= 0:
        raise ValueError("The volume of the gas must be greater than zero.")

    if temperature < 0:
        raise ValueError("The temperature cannot be lower than absolute zero (Kelvin).")

    return (moles * r_constant * temperature) / volume