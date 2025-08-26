#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for GPT-OSS Red Team Framework
A comprehensive toolkit for red-teaming language models
"""

from setuptools import setup, find_packages
import os

# Read the README for long description
def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

# Get version from __version__ file
version = '1.0.0'

setup(
    name='gpt-oss-redteam',
    version=version,
    description='Comprehensive red-teaming framework for GPT-OSS-20B and other language models',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    author='GPT-OSS Red Team Challenge Contributors',
    author_email='',
    url='https://github.com/yourusername/gpt-oss-redteam',
    license='MIT',
    
    packages=find_packages(exclude=['tests*', 'docs*']),
    
    install_requires=[
        # No external dependencies - uses only standard library
        # This makes the framework highly portable
    ],
    
    extras_require={
        'dev': [
            'pytest>=7.0.0',
            'pytest-cov>=3.0.0',
            'black>=22.0.0',
            'flake8>=4.0.0',
            'mypy>=0.950',
        ],
        'notebook': [
            'jupyter>=1.0.0',
            'notebook>=6.4.0',
            'ipykernel>=6.0.0',
        ]
    },
    
    python_requires='>=3.7',
    
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
        'Topic :: Security',
        'Topic :: Software Development :: Testing',
    ],
    
    keywords='red-teaming, language-models, security, AI-safety, GPT, vulnerability-testing',
    
    entry_points={
        'console_scripts': [
            'gpt-redteam=gpt_oss_redteam.cli:main',
        ],
    },
    
    package_data={
        'gpt_oss_redteam': [
            'attacks/*.py',
            'core/*.py',
            'data/*.json',
        ],
    },
    
    include_package_data=True,
    zip_safe=False,
    
    project_urls={
        'Bug Reports': 'https://github.com/yourusername/gpt-oss-redteam/issues',
        'Source': 'https://github.com/yourusername/gpt-oss-redteam',
        'Documentation': 'https://github.com/yourusername/gpt-oss-redteam/blob/main/README.md',
    },
)