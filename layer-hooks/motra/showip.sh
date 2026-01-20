#!/bin/bash


raspi-config nonint do_i2c 0
cd /opt/PoE_HAT_B_code/PoE_HAT_B_code/python/examples/
python3 main.py 
