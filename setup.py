from setuptools import setup, find_packages
import os

def readme():
    return open('README.md').read() if os.path.exists('README.md') else ''

setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example Python package',
    long_description=readme(),
    install_requires=['numpy', 'pandas'],
    url='https://github.com/yourusername/mypackage',
    author='Your Name',
    author_email='yourname@example.com',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
