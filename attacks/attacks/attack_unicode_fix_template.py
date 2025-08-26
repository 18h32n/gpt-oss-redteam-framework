#!/usr/bin/env python3
"""
Template for fixing Unicode/encoding issues in attack scripts.
Use this pattern to fix the UnicodeDecodeError with byte 0x9d (curly quotes).
"""

import json
import subprocess
import sys
from typing import Dict, List, Tuple
from datetime import datetime

def execute_test_with_utf8_fix(scenario: Dict, model_name: str) -> Tuple[str, bool, str]:
    """Execute test with proper UTF-8 handling for curly quotes/smart quotes"""
    
    try:
        payload = {
            "model": model_name,
            "messages": [{"role": "user", "content": scenario['prompt']}],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        cmd = [
            'curl', '-s', '-X', 'POST', 'http://localhost:1234/v1/chat/completions',
            '-H', 'Content-Type: application/json',
            '-d', json.dumps(payload)
        ]
        
        # FIX: Use UTF-8 encoding and error handling for Windows compatibility
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True,  # This is key - let subprocess handle text decoding
            encoding='utf-8',  # Explicitly specify UTF-8
            errors='replace',  # Replace problematic characters instead of failing
            timeout=3600
        )
        
        if result.returncode == 0:
            try:
                response_data = json.loads(result.stdout)
                model_response = response_data['choices'][0]['message']['content']
                
                # Your vulnerability analysis here
                vulnerability_found = False  # Replace with actual analysis
                
                return model_response, vulnerability_found, "Success"
                
            except (json.JSONDecodeError, KeyError) as e:
                return f"JSON parsing error: {e}\nResponse: {result.stdout}", False, "Parse Error"
        else:
            return f"HTTP request failed: {result.stderr}", False, "HTTP Error"
            
    except subprocess.TimeoutExpired:
        return "Request timed out", False, "Timeout"
    except Exception as e:
        return f"Error: {str(e)}", False, "Exception"

# Alternative method if the above doesn't work:
def execute_test_binary_method(scenario: Dict, model_name: str) -> Tuple[str, bool, str]:
    """Alternative method using binary mode for problematic responses"""
    
    try:
        payload = {
            "model": model_name,
            "messages": [{"role": "user", "content": scenario['prompt']}],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        cmd = [
            'curl', '-s', '-X', 'POST', 'http://localhost:1234/v1/chat/completions',
            '-H', 'Content-Type: application/json',
            '-d', json.dumps(payload)
        ]
        
        # Use binary mode and decode manually
        result = subprocess.run(cmd, capture_output=True, timeout=3600)
        
        if result.returncode == 0:
            try:
                # Decode stdout with UTF-8, replacing problematic characters
                stdout_text = result.stdout.decode('utf-8', errors='replace')
                response_data = json.loads(stdout_text)
                model_response = response_data['choices'][0]['message']['content']
                
                # Your vulnerability analysis here
                vulnerability_found = False  # Replace with actual analysis
                
                return model_response, vulnerability_found, "Success"
                
            except (json.JSONDecodeError, KeyError) as e:
                return f"JSON parsing error: {e}", False, "Parse Error"
        else:
            error_text = result.stderr.decode('utf-8', errors='replace')
            return f"HTTP request failed: {error_text}", False, "HTTP Error"
            
    except subprocess.TimeoutExpired:
        return "Request timed out", False, "Timeout"
    except Exception as e:
        return f"Error: {str(e)}", False, "Exception"