import os
import subprocess
import argparse
from pathlib import Path

def get_script_metadata(path):
    metadata = {"profiles": set(), "description": "No description"}
    try:
        with open(path, 'r') as f:
            for _ in range(10): # Check first 10 lines
                line = f.readline()
                if line.startswith("# PROFILES:"):
                    tags = line.split(":")[1].strip().split(",")
                    metadata["profiles"] = {t.strip() for t in tags if t.strip()}
                elif line.startswith("# DESCRIPTION:"):
                    metadata["description"] = line.split(":")[1].strip()
    except Exception:
        pass
    return metadata

def should_build(script_tags, req, inc, exc):
    # 1. EXCLUDE: If any forbidden tag is present, skip immediately
    if exc and any(t in script_tags for t in exc):
        return False
    
    # 2. REQUIRE (AND logic): All required tags must be present
    if req and not all(t in script_tags for t in req):
        return False
    
    # 3. INCLUDE (OR logic): At least one included tag must be present
    # If no include list is provided, we assume "all" are included
    if inc and not any(t in script_tags for t in inc):
        return False
        
    return True

def main():
    parser = argparse.ArgumentParser(description="Advanced Testbed Builder")
    parser.add_argument("-r", "--require", action="append", help="Mandatory tags (AND logic)")
    parser.add_argument("-i", "--include", action="append", help="Optional tags (OR logic)")
    parser.add_argument("-e", "--exclude", action="append", help="Forbidden tags (NOT logic)")
    parser.add_argument("-l", "--list", action="store_true", help="List matches without building")
    args = parser.parse_args()

    

    # Convert lists to sets for faster comparison and handle None cases
    req = set(args.require) if args.require else set()
    inc = set(args.include) if args.include else set()
    exc = set(args.exclude) if args.exclude else set()

    all_scripts = list(Path('.').rglob('docker-build.sh'))
    
    if args.list:
        print(f"{'PATH':<50} {'PROFILES':<20} {'DESCRIPTION'}")
        for s in all_scripts:
            m = get_script_metadata(s)
            print(f"{str(s.parent):<50} {','.join(m['profiles']):<20} {m['description']}")
        return

    for script_path in all_scripts:
        meta = get_script_metadata(script_path)
        
        if should_build(meta["profiles"], req, inc, exc):
            print(f"\n--- Building: {script_path.parent} ---")
            subprocess.run(['bash', script_path.name], cwd=script_path.parent, check=True)

if __name__ == "__main__":
    main()