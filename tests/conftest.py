"""Load the repository root as the package ``gah_skydive`` (the plugin uses relative imports).

The tests need ga-harness itself: run them with a Python environment where ``ga_harness``
is importable, e.g. the virtual environment of a GenericAgent-Harness checkout.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if "gah_skydive" not in sys.modules:
    spec = importlib.util.spec_from_loader("gah_skydive", loader=None, is_package=True)
    package = importlib.util.module_from_spec(spec)
    package.__path__ = [str(ROOT)]
    sys.modules["gah_skydive"] = package
