"""Compatibility shim forwarding to ``pycxx.std.typenames``."""

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pycxx.std.typenames")
