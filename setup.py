# from setuptools import setup, find_packages
from setuptools import setup, find_namespace_packages


setup(
    name='xskill',
    version='0.1',
    # packages=find_packages(),
    packages=find_namespace_packages(
        where=".",
        include=["xskill", "xskill.*"]
    ),
    install_requires=[
        # list packages here, e.g., 'requests',
    ],
)