"""Model package init (scaffolded).

Submodules are imported EAGERLY: a declarative model registers its table on
Base.metadata as a side effect of import, so `Base.metadata.create_all()` only
sees models that something has already imported.
"""
import importlib as _importlib
import pkgutil as _pkgutil

for _module in _pkgutil.iter_modules(__path__):
    if not _module.name.startswith("_"):
        _importlib.import_module(f"{__name__}.{_module.name}")

del _importlib, _pkgutil
