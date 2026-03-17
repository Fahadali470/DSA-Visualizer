import json
import subprocess
import os
from django.conf import settings

def execute_cpp_engine(input_data):
    """
    Execute C++ engine with input data and return trace result
    """
    try:
        engine_path = settings.CPP_ENGINE_PATH
        
        if not os.path.exists(engine_path):
            return False, "C++ engine binary not found. Please compile the engine first."
        
        # Convert input to JSON string
        input_json = json.dumps(input_data)
        
        # Execute C++ engine with timeout
        process = subprocess.Popen(
            [engine_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Set timeout to 5 seconds
        try:
            stdout, stderr = process.communicate(input=input_json, timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            return False, "Execution timeout after 5 seconds"
        
        if process.returncode != 0:
            return False, f"Engine error: {stderr}"
        
        # Parse output JSON
        try:
            result = json.loads(stdout)
            if not result.get('success', False):
                return False, result.get('error', 'Unknown engine error')
            return True, result
        except json.JSONDecodeError:
            return False, f"Invalid JSON output from engine"
    
    except Exception as e:
        return False, str(e)