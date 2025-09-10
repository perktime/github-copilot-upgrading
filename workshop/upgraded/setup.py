# Minimal shim for PEP 621/pyproject.toml-based builds.
# This file intentionally avoids any import-time bootstrapping.
from setuptools import setup

# When run by legacy tooling this will delegate to setuptools; modern
# PEP 517-aware tooling will prefer the metadata in pyproject.toml.
setup()

