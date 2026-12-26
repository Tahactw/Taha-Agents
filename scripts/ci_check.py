#!/usr/bin/env python3
import pathlib, re, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
md=list(ROOT.rglob('*.md'))
def lint():
    bad=[]
    for f in md:
        text=f.read_text(encoding='utf-8')
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', text):
            target=target.strip().split('#')[0]
            if not target or '://' in target or target.startswith(('mailto:','#')): continue
            if not (f.parent/target).resolve().exists(): bad.append(f'{f.relative_to(ROOT)} -> {target}')
    if bad: raise SystemExit('broken relative links:\n'+'\n'.join(bad))
    print(f'lint ok: {len(md)} markdown files')
def test():
    spec=(ROOT/'SPEC.md').read_text(encoding='utf-8')
    for section in ('## Architecture','## API / work contracts','## Ownership','## Merge gate'):
        assert section in spec, section
    for f in ROOT.rglob('*.pdf'):
        assert f.read_bytes()[:5]==b'%PDF-', f
    print('tests ok: SPEC contract and PDF headers')
def build():
    files=[f for f in ROOT.rglob('*') if f.is_file() and '.git' not in f.parts]
    assert files
    print(f'build ok: {len(files)} files inventoried')
{'lint':lint,'test':test,'build':build}[sys.argv[1]]()
