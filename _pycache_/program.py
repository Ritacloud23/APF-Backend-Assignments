import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import functions
import functions as f
from functions import *
from functions import square_root
from functions import square_root as sqr

answer = functions.square_root(16)
print(answer)

answer = square_root(32)
print(answer)

answer = sqr(36)
print(answer)

answer = f.square_root(9)
print(answer)

answer = square_root(16) + square_root(9)
print(answer)