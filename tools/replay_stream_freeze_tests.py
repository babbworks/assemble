#!/usr/bin/env python3
"""Run pinned Stream freeze tests without modifying the Stream checkout.

One upstream test embeds a machine-specific absolute fixture path. This runner
redirects exactly that read to the hash-verified pack copy and reports the
substitution; an unmodified upstream run does not pass on this machine.
"""
import argparse
import builtins
import hashlib
import re
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assemble.reference import SPEC_SHA256, verify_freeze_pack


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stream_checkout', type=Path)
    parser.add_argument('--layout', choices=('pack', 'lab'), required=True)
    args = parser.parse_args()
    root = args.stream_checkout.resolve(strict=True)
    pack = root / 'design/gen-spec-2-reference-pack'
    verify_freeze_pack(str(pack))
    if hashlib.sha256((root / 'spec/versions/gen-spec-2.md').read_bytes()).hexdigest() != SPEC_SHA256:
        raise ValueError('checkout spec differs from freeze spec')
    canonical = pack / 'conformance'
    layout = canonical if args.layout == 'pack' else root / 'labs/2026-12-18-kernel-holes-fix'
    for folder in ('tests', 'stream_kernel'):
        approved = {p.name for p in (canonical / folder).glob('*.py')}
        actual = {p.name for p in (layout / folder).glob('*.py')}
        if approved != actual:
            raise ValueError('layout file set differs: ' + folder)
        for filename in approved:
            if (canonical / folder / filename).read_bytes() != (layout / folder / filename).read_bytes():
                raise ValueError('layout file differs from verified pack: ' + folder + '/' + filename)
    if (canonical / 'second_kernel.py').read_bytes() != (layout / 'second_kernel.py').read_bytes():
        raise ValueError('layout second kernel differs from verified pack')
    fixture = pack / 'reference/pairs-crosswalk.csv'  # verified above via manifest
    source = (canonical / 'tests/test_category.py').read_text()
    matches = re.findall(r'open\("([^"]*/signature-census-pairs-lab/data/pairs-crosswalk\.csv)"\)', source)
    if len(matches) != 1:
        raise ValueError('unexpected upstream fixture reference')
    old_path = matches[0]
    original_open = builtins.open
    substitutions = []

    def redirected(file, *a, **kw):
        if str(file) == old_path:
            substitutions.append(str(fixture))
            file = fixture
        return original_open(file, *a, **kw)

    builtins.open = redirected
    sys.path.insert(0, str(layout))
    try:
        suite = unittest.defaultTestLoader.discover(str(layout / 'tests'))
        result = unittest.TextTestRunner(verbosity=1).run(suite)
    finally:
        builtins.open = original_open
    print(f'Fixture substitutions: {len(substitutions)}; layout: {args.layout}; verified pack entries: 58')
    if not result.wasSuccessful() or result.testsRun != 214 or result.skipped or len(substitutions) != 1:
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
