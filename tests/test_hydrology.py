import numpy as np
from soil_science.hydrology import (
    soil_water_retention_vg,
    green_ampt_infiltration,
    penman_monteith_et,
    soil_moisture_balance
)


def test_soil_water_retention_vg():
    """Test the van Genuchten soil water retention model."""
    pressure_head = -1.0  # m
    theta_r = 0.05
    theta_s = 0.45
    alpha = 0.1
    n = 1.5

    m = 1 - 1 / n
    expected_theta = (theta_r + (theta_s - theta_r) /
                      (1 + (alpha * abs(pressure_head))**n)**m)

    theta = soil_water_retention_vg(
        pressure_head, theta_r, theta_s, alpha, n
    )
    assert np.isclose(theta, expected_theta)


def test_green_ampt_infiltration():
    """Test the Green-Ampt infiltration model."""
    k_s = 5e-5  # m/s
    psi = 0.15  # m
    delta_theta = 0.2
    F = 0.01    # m

    expected_f = k_s * (1 + (psi * delta_theta) / F)
    f = green_ampt_infiltration(k_s, psi, delta_theta, F)
    assert np.isclose(f, expected_f)


def test_penman_monteith_et():
    """Test the Penman-Monteith evapotranspiration model."""
    net_rad = 15  # MJ/m^2/day
    temp = 20     # °C
    vpd = 1.5     # kPa
    ra = 200      # s/m
    rs = 70       # s/m

    # Expected value calculated with the same constants as in the function
    expected_et0 = 3.768
    et0 = penman_monteith_et(net_rad, temp, vpd, ra, rs)
    assert np.isclose(et0, expected_et0, atol=0.01)


def test_soil_moisture_balance():
    """Test the daily soil moisture balance model."""
    precip = np.array([10, 0, 5, 0, 20])
    et_ref = np.array([3, 3, 3, 4, 2])
    awc = 100
    initial_sm = 80

    # Manual calculation:
    # Day 1: 80 + 10 - 3 = 87
    # Day 2: 87 + 0 - 3 = 84
    # Day 3: 84 + 5 - 3 = 86
    # Day 4: 86 + 0 - 4 = 82
    # Day 5: 82 + 20 - 2 = 100 (capped at AWC, drainage = 0)
    expected_sm = np.array([87, 84, 86, 82, 100])
    expected_drainage = np.array([0, 0, 0, 0, 0])

    sm, drainage = soil_moisture_balance(precip, et_ref, awc, initial_sm)

    assert np.allclose(sm, expected_sm)
    assert np.allclose(drainage, expected_drainage)


def test_soil_moisture_balance_with_drainage():
    """Test soil moisture balance with drainage."""
    precip = np.array([30])
    et_ref = np.array([5])
    awc = 100
    initial_sm = 90

    # 90 + 30 - 5 = 115. Capped at 100, so drainage is 15.
    expected_sm = np.array([100])
    expected_drainage = np.array([15])

    sm, drainage = soil_moisture_balance(precip, et_ref, awc, initial_sm)
    assert np.allclose(sm, expected_sm)
    assert np.allclose(drainage, expected_drainage)
