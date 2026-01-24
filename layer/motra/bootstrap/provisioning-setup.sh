#!/bin/bash

echo "Starting first time setup ..."

echo "Generating network configuration ..."
netplan generate
netplan apply

echo "Resizing file system ..."

parted "/dev/mmcblk0" ---pretend-input-tty <<EOF
resizepart
2
yes
100%
quit
EOF

resize2fs /dev/mmcblk0p2

echo "done"