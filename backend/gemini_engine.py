import subprocess

def analyze_with_gemini(profile, code):
    prompt = f"""
    You are a Senior Intel Firmware Engineer. 
    Review this firmware profile: {profile}
    
    Source Code:
    {code}
    
    Return: 
    1. Critical Inefficiencies (Power/Real-time)
    2. Optimized C Code
    3. Explanation of hardware-level improvements
    """
    
    # This calls the 'gemini' CLI command directly
    process = subprocess.run(
        ['gemini', '--prompt', prompt],
        capture_output=True,
        text=True
    )
    
    if process.returncode != 0:
        return f"Error calling Gemini CLI: {process.stderr}"
        
    return process.stdout
