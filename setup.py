from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="auditor-senior-bolivia",
    version="1.0.0-beta",
    author="Auditoría Senior Bolivia",
    author_email="soporte@auditorseniorbolivia.dev",
    description="Skill de Claude MCP especializada en auditoría financiera",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/eduka5020-star/auditor-senior-bolivia",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.9",
    ],
    python_requires=">=3.9",
    install_requires=[
        "anthropic>=0.7.0",
        "fastapi>=0.104.0",
        "uvicorn>=0.24.0",
        "pydantic>=2.0.0",
    ],
)