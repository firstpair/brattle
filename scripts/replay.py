"""Turn the published Rattle test bodies into calls from a standalone client."""
from pathlib import Path
import re, sys, textwrap

repo = Path(__file__).resolve().parents[1]
src = (repo/'examples/rattle/src/lib.rt').read_text()
tests = textwrap.dedent(src.split('    use super::*;')[1].rsplit('}',1)[0]).strip()
names = re.findall(r'#\[test\]\s+fn (\w+)\(\)',tests)
assert len(names)==5 and tests.count('#[test]') == len(names)
demo = (repo/'examples/rattle/README.md').read_text().split('```rattle\n')[1].split('```')[0]
calls = ''.join('    '+n+'();\n' for n in names)
Path(sys.argv[1]).write_text('use brattle_ferry::*;\n\n' + tests.replace('#[test]\n','') +
    '\n\n'+demo.replace('fn main() {\n','fn main() {\n'+calls))
