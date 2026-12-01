#!/usr/bin/env python3
"""Check documentation integrity; does not exercise imported service implementations."""
from pathlib import Path
import csv
import hashlib
import json
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
files = [p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts]
for p in files:
    if p.suffix == '.json':
        try:
            json.loads(p.read_text())
        except (ValueError, UnicodeError) as exc:
            errors.append(f'{p.relative_to(ROOT)}: invalid JSON: {exc}')
imports = json.loads((ROOT / 'provenance/imports.json').read_text())
paths = set()
for item in imports:
    p = ROOT / item['path']
    if item['path'] in paths:
        errors.append(f'Duplicate imported path: {item["path"]}')
    paths.add(item['path'])
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != item['export_sha256']:
        errors.append(f'Import hash mismatch: {item["path"]}')
    if item['state'] == 'committed-snapshot' and not re.fullmatch('[0-9a-f]{40}', item['revision']):
        errors.append(f'Invalid source revision: {item["path"]}')
reference_files = {str(p.relative_to(ROOT)) for p in files if 'reference' == p.relative_to(ROOT).parts[0] and p != ROOT / 'reference/README.md'}
if reference_files != paths:
    errors.append('Reference manifest coverage mismatch')
for p in files:
    if p.suffix != '.md':
        continue
    content = re.sub(r'```.*?```', '', p.read_text(), flags=re.S)
    for url in re.findall(r'\[[^\]\n]+\]\(([^\s]+)\)', content):
        if re.match(r'^(?:https?://|mailto:|#)', url):
            continue
        target = unquote(url.strip('<>').split('#', 1)[0])
        if not (p.parent / target).exists():
            errors.append(f'{p.relative_to(ROOT)}: broken local link {target}')
for entry in csv.DictReader((ROOT / 'tracking/index.csv').open(newline='')):
    p = ROOT / 'tracking' / entry['file']
    with p.open(newline='') as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != int(entry['rows']) or any(None in row or None in row.values() for row in rows):
        errors.append(f'{p.name}: row count or shape mismatch')
    if len({r['id'] for r in rows}) != len(rows):
        errors.append(f'{p.name}: duplicate IDs')
    statuses = {'open', 'in_progress', 'blocked', 'done'} if entry['id'] == 'tasks' else {'accepted', 'proposed', 'open', 'superseded'}
    if any(r['status'] not in statuses for r in rows):
        errors.append(f'{p.name}: unsupported status')
patterns = {
    'credential': r'gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----',
    'personal home path': r'(?<!/example)/(?:home|Users)/[^/\s<>"\x27`\)\],;]+',
    'private IPv4': r'\b(?:192\.168|10\.\d{1,3}|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}\b',
}
for p in files:
    if p.suffix not in {'.md', '.json', '.csv', '.svg'}:
        continue
    text = p.read_text()
    for label, pattern in patterns.items():
        if re.search(pattern, text):
            errors.append(f'{p.relative_to(ROOT)}: possible {label}; inspect privately')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'PASS: {len(imports)} imported files; JSON, export hashes, source revisions, manifest coverage, local Markdown links, active registers and common disclosure patterns checked.')
print('Not checked: live services, external URLs, source-schema semantics, remote freshness or exhaustive disclosure safety.')
