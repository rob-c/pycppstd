"""Verify pycppstd forwards cleanly to pycxx.std."""

import importlib

def test_shim_forwards() -> None:
    assert importlib.import_module("pycppstd") is importlib.import_module("pycxx.std")
