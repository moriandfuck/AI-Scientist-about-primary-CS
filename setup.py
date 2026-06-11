from setuptools import setup, find_packages

setup(
    name="ai-scientist",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "fastapi>=0.109.0",
        "uvicorn>=0.27.0",
        "python-dotenv>=1.0.0",
        "httpx>=0.26.0",
        "pydantic>=2.5.3",
    ],
    entry_points={
        "console_scripts": [
            "ai-scientist=ai_scientist.main:main",
        ],
    },
)
