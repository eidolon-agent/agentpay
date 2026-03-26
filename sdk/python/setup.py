from setuptools import setup, find_packages

setup(
    name="agentpay-mpm",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "solana>=0.33.0",
        "solders>=0.21.0",
        "python-rapidjson>=1.13",
        "aiohttp>=3.9.0",
    ],
    entry_points={
        "console_scripts": [
            "agentpay=cli.agentpay_cli.main:main",
        ],
    },
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
        ],
    },
    python_requires=">=3.10",
)
