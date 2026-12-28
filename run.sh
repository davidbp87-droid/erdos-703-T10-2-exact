#!/bin/sh
set -e
nice -n 10 python3 verify.py
nice -n 10 python3 verify2.py
echo ALL CHECKS PASS
