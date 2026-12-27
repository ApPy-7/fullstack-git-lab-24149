import sys
from pathlib import Path
p = Path(sys.argv[1])
print(len(p.read_text().splitlines()) if p.exists() else 0)
