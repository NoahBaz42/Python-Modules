import importlib
import sys
import os
import site


def load_reagent(name: str) -> None:
	try:
		module = importlib.import_module(name)
	except ImportError:
		return None
	return getattr(module, "__version__", "unknown")
	