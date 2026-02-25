"""Setup configuration for advanced-wordlist-gen."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="advanced-wordlist-gen",
    version="2.0.0",
    author="Advanced WordList Team",
    description="Innovative wordlist generator with AI integration and advanced mutations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/advanced-wordlist-gen",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "openai>=1.0.0",
        "colorama>=0.4.6",
        "python-dotenv>=1.0.0",
        "tqdm>=4.66.1",
        "pydantic>=2.5.0",
        "typer>=0.9.0",
        "rich>=13.7.0",
        "numpy>=1.24.3",
    ],
    entry_points={
        "console_scripts": [
            "advanced-wordlist=src.cli:main",
        ],
    },
)
