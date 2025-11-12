from setuptools import find_packages
from setuptools import setup

setup(
    name='alexa_msgs',
    version='0.0.0',
    packages=find_packages(
        include=('alexa_msgs', 'alexa_msgs.*')),
)
