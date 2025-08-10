from setuptools import setup, find_packages

setup(
    name="spacy_english_analyzer",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)
