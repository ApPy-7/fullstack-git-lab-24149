import sys
from pathlib import Path
p = Path(sys.argv[1])
print(len(p.read_text().splitlines()) + 1 if p.exists() else 1)
