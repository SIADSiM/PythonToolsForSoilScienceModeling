import numpy as np
from soil_science.biogeochemistry import (
    soil_respiration,
    nitrogen_mineralization,
    soil_carbon_decomposition
)


def test_soil_respiration():
    """Test the Q10 soil respiration model."""
    base_rate = 2.5
    temp = 25  # 10 degrees above ref_temp
    q10 = 2.0
    ref_temp = 15.0

    # Expected rate should be base_rate * 2
    expected_rate = base_rate * q10**((temp - ref_temp) / 10.0)
    rate = soil_respiration(base_rate, temp, q10, ref_temp)
    assert np.isclose(rate, expected_rate)


def test_nitrogen_mineralization():
    """Test the simplified nitrogen mineralization model."""
    soc = 10.0  # kg C/m^2
    temp = 25   # °C
    moisture = 0.5  # m^3/m^3

    # Using the function's internal logic to get expected value
    k_base = 0.001
    temp_mod = 2.0**((temp - 20.0) / 10.0)
    moisture_mod = 1 - ((moisture - 0.6) / 0.4)**2
    c_decomp = soc * k_base * temp_mod * moisture_mod
    expected_n_min = c_decomp / 12.0

    n_min = nitrogen_mineralization(soc, temp, moisture)
    assert np.isclose(n_min, expected_n_min)


def test_soil_carbon_decomposition():
    """Test the simplified soil carbon decomposition model."""
    soc = 10.0
    temp = 20.0
    moisture = 0.6
    base_rate = 0.0005

    # At optimal temp and moisture, modifiers should be 1
    temp_mod = 1.0
    moisture_mod = 1.0
    expected_decomp = soc * base_rate * temp_mod * moisture_mod

    decomp = soil_carbon_decomposition(soc, temp, moisture, base_rate)
    assert np.isclose(decomp, expected_decomp)


def test_soil_carbon_decomposition_off_optimum():
    """Test carbon decomposition with non-optimal conditions."""
    soc = 10.0
    temp = 15.0
    moisture = 0.4
    base_rate = 0.0005

    temp_mod = 2.0**((temp - 20.0) / 10.0)
    moisture_mod = 1 - ((moisture - 0.6) / 0.4)**2
    expected_decomp = soc * base_rate * temp_mod * moisture_mod

    decomp = soil_carbon_decomposition(soc, temp, moisture, base_rate)
    assert np.isclose(decomp, expected_decomp)
