#!/usr/bin/env python3
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
target = os.path.join(HERE, "deadair.py")
subprocess.run([sys.executable, target] + sys.argv[1:])
