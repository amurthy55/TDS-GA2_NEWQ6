from setuptools import setup, find_packages

setup(
    name="streak_calculator",
    version="0.1.0",
    packages=find_packages(),
    py_modules=["streak"],
    install_requires=[],
    entry_points={
        'console_scripts': [],
    },
)