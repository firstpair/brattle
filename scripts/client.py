"""Copy a package's documented example, verbatim, into a fresh pier client."""
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
lang, out = sys.argv[1:]
readme = (root / 'examples' / lang / 'README.md').read_text()
code = readme.split('```' + lang + '\n')[1].split('```')[0]
Path(out).write_text(code)
