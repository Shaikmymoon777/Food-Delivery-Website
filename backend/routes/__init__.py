"""Package init (scaffolded).

Submodules resolve on attribute access, so importing this package and then
reaching for one of its modules works without importing them all up front.
"""
import importlib


def __getattr__(name):
    try:
        return importlib.import_module(f"{__name__}.{name}")
    except ModuleNotFoundError as exc:
        # AttributeError, not ImportError, so hasattr() and
        # getattr(obj, name, default) keep behaving normally for names that
        # are not submodules.
        raise AttributeError(name) from exc
