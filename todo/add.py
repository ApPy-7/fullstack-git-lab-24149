import sys
from pathlib import Path
with Path(sys.argv[1]).open("a", encoding="utf-8") as f:
    f.write(sys.argv[2]+"\n")
