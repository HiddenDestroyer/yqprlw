# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
# This file is dual licensed under the terms of the Apache License, Version
# 2.0, and the BSD License. See the LICENSE file in the root of this repository
# for complete details.

import os
import typing

from cryptography_vectors.__about__ import __version__

__all__ = [
    "__version__",
]


def open_vector_file(filename: str, mode: str) -> typing.IO:
    base = os.path.dirname(__file__)
    return open(os.path.join(base, filename), mode)
