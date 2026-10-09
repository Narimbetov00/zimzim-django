from setuptools import find_packages, setup

setup(
    name="zimzim-django",
    version="0.1.0",
    packages=find_packages(exclude=["tests*", "examples*"]),
    include_package_data=True,
    install_requires=[
        "httpx>=0.25.0",
        "pydantic>=2.0.0",
    ],
    extras_require={
        "django": ["Django>=3.2"],
        "test": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "pytest-mock>=3.10.0",
            "respx>=0.20.0",
        ],
    },
)
