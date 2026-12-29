#!/usr/bin/env python3
"""Index public Blood builders and link to their use in the gallery."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
examples = {}
for path in sorted((root / 'pkg/gallery').glob('*.blood')):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        for name in re.findall(r'zrowui_fluidkit\.(\w+)<', line):
            examples.setdefault(name, f'[{path.stem}]({path.relative_to(root)}#L{n})')

builders = {}
for path in sorted((root / 'pkg/fluidkit').glob('*.blood')):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        match = re.match(r'pub fn (\w+)<Msg\b', line)
        if match:
            name = match[1]
            builders[name] = f'[`{name}`]({path.relative_to(root)}#L{n})'

out = ['# Native view builders', '', 'Follow a builder for its exact signature or open the first gallery call. A blank example means the gallery does not call the function directly. See [native coverage](README.md#native-coverage) for behavior and limits.', '', '| Builder | Example |', '| --- | --- |']
for name in sorted(builders):
    out.append(f'| {builders[name]} | {examples.get(name, "")} |')
(root / 'API.md').write_text('\n'.join(out) + '\n')
