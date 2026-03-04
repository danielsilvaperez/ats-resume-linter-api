from setuptools import setup, find_packages

setup(
    name="ats-resume-linter-api",
    version="0.1.0",
    description="ATS Resume Linter API",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=["fastapi>=0.115.0", "uvicorn[standard]>=0.30.0", "pydantic>=2.8.0"],
    extras_require={"dev": ["pytest>=8.3.0", "httpx>=0.27.0", "ruff>=0.6.0"]},
)
