"""Build every complete listing from the files that the compilers read."""
import re, textwrap
from pathlib import Path
root = Path(__file__).resolve().parents[1]
def read(p):
    return (root / p).read_text().strip()

files = {'blood':read('examples/blood/ferry.blood'), 'rattle':read('examples/rattle/src/lib.rt')}
def listing(lang,name):
    if name == 'pier':
        return read(f'examples/{lang}/README.md').split('```'+lang+'\n')[1].split('```')[0].strip()
    if name.startswith('test-'):
        key = name[5:]
        if lang == 'rattle':
            src = files[lang].split('#[cfg(test)]')[1]
            return textwrap.dedent(re.search(r'(?ms)^    #\[test\]\n    fn '+key+r'\(\).*?^    }',src)[0])
        return re.search(r'(?ms)^test "'+key.replace('_',' ')+r'".*?^}',read('examples/blood/ferry_tests.blood'))[0]
    return re.search(r'(?ms)^(?:#\[total\]\n)?pub fn '+name+r'\(.*?^}',files[lang])[0]

def fence(s,lang):
    return f'```{lang}\n{s}\n```'
def insert(m):
    kind,name = m.groups()
    if kind == 'file':
        assert name.startswith('examples/') and '..' not in name
        return fence(read(name),name.split('.')[-1])
    if kind == 'pair':
        cards=[]
        for lang in files:
            code = fence(listing(lang,name),lang)
            cards.append('::: {.listing .'+lang+'}\n**'+lang.title()+'**\n\n'+code+'\n:::')
        return '::::: {.twin}\n'+'\n\n'.join(cards)+'\n:::::'
    return fence(listing(kind,name),kind)

chapters=sorted((root/'book').glob('[0-9][0-9]-*.md'))
assert len(chapters)>=10
pages=[]
for n,p in enumerate(chapters,1):
    s=read(p)
    assert s.startswith(f'# {n}. ') and s.count('\n# ')==0,p
    pages.append(re.sub(r'(?m)^@@(pair|blood|rattle|file) (.+)$',insert,s))
out='\n\n'.join(pages)+'\n'
assert '@@' not in out and 'TODO' not in out
for name in ('offer','reserve','board','decode','load','charter','pier'):
    for lang in files:
        assert listing(lang,name) in out
(root/'build').mkdir(exist_ok=True)
(root/'build/brattle.md').write_text(out)
print(len(pages),'chapters,',len(out.split()),'words including code')
