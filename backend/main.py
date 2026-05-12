import sys
from parser import extract_patterns
from analyzer import build_profile
from gemini_engine import analyze_with_gemini
from critic_agent import grill_code

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <file_path>")
        return

    file_path = sys.argv[1]
    with open(file_path, "r") as f:
        code = f.read()

    # 1. Local Logic
    patterns = extract_patterns(code)
    profile = build_profile(code, patterns)

    # 2. AI Optimization
    print("\n--- PHASE 1: AI OPTIMIZATION ---")
    optimized_result = analyze_with_gemini(profile, code)
    print(optimized_result)

    # 3. Validation
    print("\n" + "="*50)
    print("--- PHASE 2: VALIDATION ---")
    print("="*50)
    
    critique = grill_code(optimized_result)
    print(critique)

if __name__ == "__main__":
    main()
