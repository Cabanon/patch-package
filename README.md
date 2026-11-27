# patch-package

![PyPI - Python Version](https://img.shields.io/pypi/pyversions/patch-package)
![PyPI](https://img.shields.io/pypi/v/patch-package)

**patch-package** is a Python library to automatically create and apply patches from changes made in installed packages. It is heavily inspired by [patch-package](https://github.com/ds300/patch-package) which is the equivalent for Node packages.

## Features

- Compatible with Python 3.8+
- Automatic code change detection between installed package and package source from pip
- Prevent patching when version or code are mismatching
- Automatic matching between import names and package names (e.g. yaml -> PyYAML) and fuzzy matching (e.g. request -> requests)

## Usage

Install the library from PyPI

    pip install patch-package

Make a change in one of your installed package and then generate the corresponding patch

    patch-package <package-name>

All text files of the package are compared by default (binary files are skipped). To limit the comparison to specific file types, pass `-e`/`--extension` (repeatable)

    patch-package <package-name> -e py -e js

Then when reinstalling the package you can apply back your patches

    patch-package

All patches are contained in the _patches/_ folder so it can be commited to git and reapply whenever you want

## Development

Install the library in editable mode

    uv pip install -e .

Do whatever modifications you want and file a pull request, thanks !
