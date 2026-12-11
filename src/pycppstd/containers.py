"""Compatibility shim forwarding to ``pycxx.std.containers``."""

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pycxx.std.containers")
