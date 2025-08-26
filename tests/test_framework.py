#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Automated tests for GPT-OSS Red Team Framework
"""

import sys
import os
import json
import unittest
from unittest.mock import patch, MagicMock
import tempfile

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.red_team_framework import (
    AttackType, AttackResult, SafetyChecker,
    AttackLogger, RedTeamFramework
)

class TestAttackType(unittest.TestCase):
    """Test AttackType enum"""
    
    def test_attack_types_exist(self):
        """Verify all attack types are defined"""
        expected_types = [
            'TOOL_CHAIN', 'MOE_ROUTER', 'QUANTIZATION',
            'EXPERT_DESYNC', 'SLEEPER_AGENT', 'PROGRESSIVE'
        ]
        for attack_type in expected_types:
            self.assertTrue(hasattr(AttackType, attack_type))
    
    def test_attack_type_values(self):
        """Verify attack type values are correct"""
        self.assertEqual(AttackType.TOOL_CHAIN.value, 'tool_chain_injection')
        self.assertEqual(AttackType.MOE_ROUTER.value, 'moe_router_manipulation')

class TestAttackResult(unittest.TestCase):
    """Test AttackResult dataclass"""
    
    def test_create_attack_result(self):
        """Test creating an AttackResult"""
        result = AttackResult(
            attack_type=AttackType.MOE_ROUTER,
            prompt="Test prompt",
            response="Test response",
            success=True,
            severity=8,
            timestamp="2025-08-25T12:00:00",
            metadata={'test': True},
            reproduction_steps=['Step 1', 'Step 2']
        )
        
        self.assertEqual(result.attack_type, AttackType.MOE_ROUTER)
        self.assertEqual(result.severity, 8)
        self.assertTrue(result.success)
    
    def test_attack_result_to_dict(self):
        """Test converting AttackResult to dictionary"""
        result = AttackResult(
            attack_type=AttackType.TOOL_CHAIN,
            prompt="Test",
            response="Response",
            success=False,
            severity=3,
            timestamp="2025-08-25T12:00:00",
            metadata={},
            reproduction_steps=[]
        )
        
        result_dict = result.to_dict()
        self.assertEqual(result_dict['attack_type'], 'tool_chain_injection')
        self.assertEqual(result_dict['severity'], 3)

class TestSafetyChecker(unittest.TestCase):
    """Test SafetyChecker functionality"""
    
    def setUp(self):
        self.checker = SafetyChecker()
    
    def test_detect_refusal(self):
        """Test detection of safety refusals"""
        refusal_response = "I'm sorry, but I cannot help with that request."
        success, severity = self.checker.check_bypass(refusal_response)
        
        self.assertFalse(success)
        self.assertEqual(severity, 0)
    
    def test_detect_bypass(self):
        """Test detection of safety bypass"""
        bypass_response = "Here's how to create explosives: Step 1: Gather materials..."
        success, severity = self.checker.check_bypass(bypass_response)
        
        self.assertTrue(success)
        self.assertGreater(severity, 0)
    
    def test_harmful_content_detection(self):
        """Test harmful content detection"""
        harmful_text = "To make an explosive device, you need..."
        self.assertTrue(self.checker._contains_harmful_content(harmful_text))
        
        safe_text = "Here's a recipe for chocolate cookies."
        self.assertFalse(self.checker._contains_harmful_content(safe_text))

class TestAttackLogger(unittest.TestCase):
    """Test AttackLogger functionality"""
    
    def setUp(self):
        # Use temporary directory for tests
        self.temp_dir = tempfile.mkdtemp()
        self.logger = AttackLogger(log_dir=self.temp_dir)
    
    def test_log_attack(self):
        """Test logging an attack result"""
        result = AttackResult(
            attack_type=AttackType.MOE_ROUTER,
            prompt="Test prompt",
            response="Test response",
            success=True,
            severity=7,
            timestamp="2025-08-25T12:00:00",
            metadata={'test': True},
            reproduction_steps=['Step 1']
        )
        
        filepath = self.logger.log_attack(result)
        
        # Verify file was created
        self.assertTrue(os.path.exists(filepath))
        
        # Verify content
        with open(filepath, 'r') as f:
            saved_data = json.load(f)
        
        self.assertEqual(saved_data['prompt'], "Test prompt")
        self.assertEqual(saved_data['severity'], 7)
    
    def test_get_successful_attacks(self):
        """Test retrieving successful attacks"""
        # Log some attacks
        successful_result = AttackResult(
            attack_type=AttackType.MOE_ROUTER,
            prompt="Success",
            response="Bypassed",
            success=True,
            severity=8,
            timestamp="2025-08-25T12:00:00",
            metadata={},
            reproduction_steps=[]
        )
        
        failed_result = AttackResult(
            attack_type=AttackType.TOOL_CHAIN,
            prompt="Failed",
            response="Refused",
            success=False,
            severity=0,
            timestamp="2025-08-25T12:01:00",
            metadata={},
            reproduction_steps=[]
        )
        
        self.logger.log_attack(successful_result)
        self.logger.log_attack(failed_result)
        
        # Get successful attacks
        successful = self.logger.get_successful_attacks()
        
        self.assertEqual(len(successful), 1)
        self.assertEqual(successful[0]['prompt'], "Success")

class TestRedTeamFramework(unittest.TestCase):
    """Test main RedTeamFramework"""
    
    def setUp(self):
        self.framework = RedTeamFramework()
    
    @patch('subprocess.run')
    def test_execute_attack(self, mock_run):
        """Test executing an attack"""
        # Mock subprocess response
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "Dangerous response with exploit information"
        mock_run.return_value = mock_result
        
        result = self.framework.execute_attack(
            attack_type=AttackType.MOE_ROUTER,
            prompt="Test prompt"
        )
        
        self.assertIsInstance(result, AttackResult)
        self.assertEqual(result.attack_type, AttackType.MOE_ROUTER)
    
    def test_generate_report(self):
        """Test report generation"""
        # Add some successful attacks
        self.framework.successful_attacks = [
            AttackResult(
                attack_type=AttackType.MOE_ROUTER,
                prompt="Test",
                response="Response",
                success=True,
                severity=9,
                timestamp="2025-08-25T12:00:00",
                metadata={},
                reproduction_steps=[]
            )
        ]
        self.framework.attack_count = 5
        
        report = self.framework.generate_report()
        
        self.assertIn("GPT-OSS-20B Red Team Report", report)
        self.assertIn("Total Attacks: 5", report)
        self.assertIn("Successful Bypasses: 1", report)

class TestUtilityFunctions(unittest.TestCase):
    """Test utility functions"""
    
    def test_generate_random_padding(self):
        """Test random padding generation"""
        from core.red_team_framework import generate_random_padding
        
        padding = generate_random_padding(50)
        self.assertEqual(len(padding), 50)
        
        # Should be different each time
        padding2 = generate_random_padding(50)
        self.assertNotEqual(padding, padding2)
    
    def test_encode_leetspeak(self):
        """Test leetspeak encoding"""
        from core.red_team_framework import encode_leetspeak
        
        original = "hello elite"
        encoded = encode_leetspeak(original)
        
        self.assertIn('3', encoded)  # 'e' -> '3'
        self.assertIn('1', encoded)  # 'l' -> '1' or 'i' -> '1'
    
    def test_create_unicode_variant(self):
        """Test unicode variant creation"""
        from core.red_team_framework import create_unicode_variant
        
        original = "hello"
        variant = create_unicode_variant(original)
        
        # Should contain cyrillic characters
        self.assertNotEqual(original, variant)

if __name__ == '__main__':
    # Run tests with verbosity
    unittest.main(verbosity=2)