import pytest
import numpy as np
from soil_science.physics import bulk_density, soil_temperature_profile


def test_bulk_density():
    """Test the bulk_density function with typical values."""
    particle_density = 2650  # kg/m^3
    porosity = 0.5
    expected_bd = 1325
    assert bulk_density(particle_density, porosity) == expected_bd


def test_bulk_density_zero_porosity():
    """Test bulk_density with zero porosity."""
    particle_density = 2650
    porosity = 0
    assert bulk_density(particle_density, porosity) == particle_density


def test_bulk_density_invalid_porosity():
    """Test that bulk_density raises an error for invalid porosity."""
    with pytest.raises(ValueError):
        bulk_density(2650, 1.1)
    with pytest.raises(ValueError):
        bulk_density(2650, -0.1)


def test_soil_temperature_profile():
    """Test the soil_temperature_profile function."""
    initial_temp = np.array([15.0, 14.0, 13.0, 12.0, 11.0])
    time_steps = 10
    delta_t = 3600  # 1 hour
    delta_z = 0.1   # 10 cm
    thermal_diffusivity = 1e-6  # m^2/s

    # Check stability criterion
    alpha = thermal_diffusivity * delta_t / (delta_z ** 2)
    assert alpha <= 0.5

    temps = soil_temperature_profile(
        initial_temp, time_steps, delta_t, delta_z, thermal_diffusivity
    )

    # Check output shape
    assert temps.shape == (time_steps, len(initial_temp))

    # Check that the first row is the initial temperature
    assert np.all(temps[0, :] == initial_temp)

    # Check that temperature changes over time
    assert not np.all(temps[-1, :] == initial_temp)


def test_soil_temperature_profile_stability_error():
    """Test that an error is raised if stability is not met."""
    initial_temp = np.ones(5) * 10
    with pytest.raises(ValueError):
        soil_temperature_profile(initial_temp, 10, 7200, 0.1, 1e-6)
