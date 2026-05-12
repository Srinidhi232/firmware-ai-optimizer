import subprocess

def grill_code(optimized_output):
    prompt = f"""
    You are a Lead Intel Validation Engineer. 
    A junior dev proposed this optimized firmware:
    
    {optimized_output}
    
    Find 3 potential "silent killers" (bugs) in this code. 
    Focus on:
    - Race conditions with the 'volatile' flag.
    - What happens if read_sensor() hangs?
    - Are interrupts handled safely?
    
    Be technically aggressive.
    """
    
    process = subprocess.run(
        ['gemini', '--prompt', prompt],
        capture_output=True,
        text=True
    )
    
    return process.stdout
