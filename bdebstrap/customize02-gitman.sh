#!/bin/bash

set -eu

echo "##### Setting up gitman "

mkdir -p MOTRA-Playbook
cd MOTRA-Playbook

if [ -d ".git" ]; then
    echo "Cache hit: Updating existing repository..."
    git remote set-url origin https://github.com/Laboratory-for-Safe-and-Secure-Systems/MOTRA-Playbook  # Ensures the URL is correct
    git fetch origin
    git reset --hard origin/main    # Overrides local changes with repo state
    git clean -fdx                  # CRITICAL: Removes cached build artifacts/leftovers
else
    echo "Cache miss: Cloning fresh..."
    git clone https://github.com/Laboratory-for-Safe-and-Secure-Systems/MOTRA-Playbook .
fi

git checkout sudoless

poetry="$IGconf_motra_poetry_home/bin/poetry"
$poetry --version
$poetry -P meta install
eval $($poetry -P meta env activate)

# did we copy the required files?
cd meta/gitman
# gitman install motra
# gitman install motra-private
gitman install opc-tools
gitman install seclists
# gitman install recon
# gitman install exploit
