#!/usr/bin/env python3
"""
Matrix Virtual Environment Detector

This module determines whether the current Python interpreter
is running inside a virtual environment or in the global system
environment.

It uses:

- sys.base_prefix → Original Python installation path.
- sys.prefix → Active interpreter environment path.
- sys.executable → Path to the running Python binary.
- os.path.basename() → Extracts the environment name from a path.
- site.getsitepackages() → Returns package installation directories.

If executed directly, the program displays detailed environment
information and provides guidance for creating and activating
a virtual environment when necessary.

"""

import sys
import os
import site


def is_inside_venv() -> bool:
    """
    Check whether Python is running inside a virtual environment.

    How it works:
        - sys.base_prefix:
            The installation prefix of the base (system) Python.
        - sys.prefix:
            The prefix of the currently active Python environment.

        If both values are different, Python is running inside
        a virtual environment.

    Returns:
        bool: True if inside a virtual environment,
              False otherwise.
    """
    return sys.base_prefix != sys.prefix


if __name__ == "__main__":
    """
    Main execution block.

    Uses the following functions and attributes:

    sys.executable:
        Absolute path of the Python interpreter currently running
        this script.

    os.path.basename(path):
        Extracts the last component of a filesystem path.
        Used here to obtain the virtual environment folder name.

    site.getsitepackages():
        Returns a list of global site-packages directories where
        Python installs third-party packages.

    Behavior:
        - If not inside a virtual environment:
            Displays warning and setup instructions.
        - If inside a virtual environment:
            Displays environment details and package paths.
    """

    if not is_inside_venv():
        print("MATRIX STATUS: You're still plugged in\n")

        print(f"Current Python: {sys.executable}")

        print("Virtual Environment: None detected")

        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print("\nTo enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate  # On Unix")
        print("matrix_env\\Scripts\\activate  # On Windows")

        print("\nThen run this program again")

    else:
        print("MATRIX STATUS: Welcome to the construct")

        print(f"Current Python: {sys.executable}")

        venv_name = os.path.basename(sys.prefix)
        print(f"Virtual Environment: {venv_name}")
        print(f"Environment Path: {sys.prefix}")

        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")

        try:
            paths = site.getsitepackages()
        except AttributeError:
            paths = "Standard paths not found"

        print(f"Package installation path: {paths}")
