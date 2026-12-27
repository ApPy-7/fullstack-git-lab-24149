import sys
from pathlib import Path
p=Path(sys.argv[1])
print(p.read_text(encoding="utf-8") if p.exists() else "", end="")
