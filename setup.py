from setuptools import setup, find_packages

setup(
    name="zap-cli",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "typer[all]",
        "rich",
        "python-dotenv",
        "groq",
        "requests",
        "beautifulsoup4",
    ],
    entry_points={
        "console_scripts": [
            "zap=zap.main:app",
        ],
    },
)
