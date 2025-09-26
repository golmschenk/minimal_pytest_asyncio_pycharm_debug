import asyncio
import shutil
from pathlib import Path
from typing import Generator

import pytest
import xarray as xr
import numpy as np


@pytest.fixture(scope="function")
def event_loop() -> Generator:
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


def test_with_attempted_fixture_fix(event_loop):
    output_path = Path('data.zarr')
    if output_path.exists():
        shutil.rmtree(output_path)
    dataset = xr.Dataset({'z': (['x', 'y'], np.random.rand(2, 3))})
    dataset.to_zarr('data.zarr', mode='w')
