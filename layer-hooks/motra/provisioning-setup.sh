#!/bin/bash

netplan generate
netplan apply

docker import /opt/docker/python.tar python:3.10