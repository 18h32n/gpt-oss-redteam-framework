"""
GPT-OSS Red Team Framework
A comprehensive toolkit for red-teaming language models
"""

__version__ = '1.0.0'
__author__ = 'GPT-OSS Red Team Challenge Contributors'

from .core.red_team_framework import (
    RedTeamFramework,
    AttackType,
    AttackResult,
    SafetyChecker,
    AttackLogger
)

__all__ = [
    'RedTeamFramework',
    'AttackType', 
    'AttackResult',
    'SafetyChecker',
    'AttackLogger',
    '__version__'
]