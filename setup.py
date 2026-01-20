from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="topsis-garv-102303555",
    version="1.0.5",  
    author="Garv Khullar",
    author_email="garvkhullar1121@gmail.com",
    description="A Python implementation of the TOPSIS decision-making method",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/garvkhullar1121/Topsis-Garv-102303555",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "openpyxl"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "topsis=topsis.__main__:main"
        ]
    },
)
