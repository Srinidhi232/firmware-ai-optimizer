def extract_patterns(code: str):
    return {
        "has_infinite_loop": "while (1" in code or "while(1" in code,
        "uses_delay": "delay" in code,
        "uses_printf": "printf" in code,
        "polling_pattern": "while" in code and "delay" in code
    }

