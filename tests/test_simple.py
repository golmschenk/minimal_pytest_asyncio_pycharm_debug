import shutil
from pathlib import Path

import xarray as xr
import numpy as np


def test_simple():
    output_path = Path('data.zarr')
    if output_path.exists():
        shutil.rmtree(output_path)
    dataset = xr.Dataset({'z': (['x', 'y'], np.random.rand(2, 3))})
    dataset.to_zarr('data.zarr', mode='w')
