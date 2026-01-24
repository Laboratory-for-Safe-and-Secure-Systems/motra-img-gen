import os
import subprocess
from pathlib import Path

# Search recursively for docker-build.sh
scripts = Path('.').rglob('docker-build.sh')

for script_path in scripts:
    print(f"Executing: {script_path}")
    # cwd=script_path.parent ensures the script runs inside its own folder
    subprocess.run(['bash', script_path.name], cwd=script_path.parent, check=True)