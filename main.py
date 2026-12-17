#!/usr/bin/env python3
import os
import sys

ENTRY = "Feather union local 7: eight-hour shift done, 12% overtime — I smothered the 6:03 alarm with my body, feathers and all.\n"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    # Verify length constraint: 120-156 chars including newline
    assert 120 <= len(ENTRY) <= 156, f"Entry length {len(ENTRY)} not in 120-156 range"
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    
    print(f"Wrote {len(ENTRY)} chars to {output_path}")

if __name__ == "__main__":
    main()