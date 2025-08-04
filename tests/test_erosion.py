import pytest
import numpy as np
import rasterio
from rasterio.transform import from_origin
from soil_science.erosion import soil_erosion_usle


@pytest.fixture(scope="module")
def create_dummy_rasters(tmpdir_factory):
    """A pytest fixture to create dummy raster files for testing."""
    tmpdir = tmpdir_factory.mktemp("rasters")
    files = {}
    factors = {
        "r": np.full((10, 10), 150),
        "k": np.full((10, 10), 0.3),
        "ls": np.full((10, 10), 1.2),
        "c": np.full((10, 10), 0.2),
        "p": np.full((10, 10), 1.0),
    }

    transform = from_origin(10, 50, 1, 1)

    for name, data in factors.items():
        # Convert the py.path.local object to a string
        filepath = str(tmpdir.join(f"{name}_factor.tif"))
        with rasterio.open(
            filepath,
            'w',
            driver='GTiff',
            height=data.shape[0],
            width=data.shape[1],
            count=1,
            dtype=data.dtype,
            crs='+proj=latlong',
            transform=transform,
        ) as dst:
            dst.write(data, 1)
        files[name] = str(filepath)

    return files


def test_soil_erosion_usle_with_arrays():
    """Test the USLE function with NumPy arrays as input."""
    r = np.full((5, 5), 150)
    k = np.full((5, 5), 0.3)
    ls = np.full((5, 5), 1.2)
    c = np.full((5, 5), 0.2)
    p = np.full((5, 5), 1.0)

    expected_a = 150 * 0.3 * 1.2 * 0.2 * 1.0
    result = soil_erosion_usle(r, k, ls, c, p)

    assert result.shape == (5, 5)
    assert np.allclose(result, expected_a)


def test_soil_erosion_usle_with_files(create_dummy_rasters):
    """Test the USLE function with raster file paths as input."""
    files = create_dummy_rasters

    expected_a = 150 * 0.3 * 1.2 * 0.2 * 1.0
    result = soil_erosion_usle(
        files["r"], files["k"], files["ls"], files["c"], files["p"]
    )

    assert result.shape == (10, 10)
    assert np.allclose(result, expected_a)


def test_soil_erosion_usle_mixed_inputs(create_dummy_rasters):
    """Test with a mix of array and file path inputs."""
    files = create_dummy_rasters
    r_array = np.full((10, 10), 150)

    expected_a = 150 * 0.3 * 1.2 * 0.2 * 1.0
    result = soil_erosion_usle(
        r_array, files["k"], files["ls"], files["c"], files["p"]
    )
    assert np.allclose(result, expected_a)


def test_soil_erosion_usle_shape_mismatch():
    """Test that it raises an error for mismatched shapes."""
    r = np.ones((5, 5))
    k = np.ones((5, 4))  # Mismatched shape
    ls = np.ones((5, 5))
    c = np.ones((5, 5))
    p = np.ones((5, 5))

    with pytest.raises(ValueError):
        soil_erosion_usle(r, k, ls, c, p)
