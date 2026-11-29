#!/bin/sh
ATOM_HOST=0.0.0.0 ATOM_PORT=8765 python3 "$(dirname "$0")/server.py"
