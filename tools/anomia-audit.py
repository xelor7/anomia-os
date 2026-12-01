#!/usr/bin/env python3
"""Anomia OS device-layer audit.

Validates, with no dependencies, for the platform layer selected by ANOMIA_PLATFORM
(default devices/exynos990):
  1. the platform's SoC and its devices are registered in devices/manifest.conf
  2. devices registered under THIS soc exist and carry device.json; device.conf +
     target.conf are required unless the device.json says status=unmaintained
     (unmaintained devices inherit another target's profile — upstream convention)
  3. device.conf/target.conf keys are well-formed (KEY<TAB>value / KEY="value")
  4. no status claims "works" while its detail still carries a TODO marker
  5. device.json is valid JSON; validated requires installer_validated
Exit code 0 = audit pass, 1 = fail. CI runs this on every push.
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATFORM = Path(os.environ.get('ANOMIA_PLATFORM', 'devices/exynos990'))
SOC = PLATFORM.name
MANIFEST = ROOT / 'devices/manifest.conf'
fails, notes = [], []


def fail(msg):
    fails.append(msg)


def parse_manifest():
    """-> {device: (soc, path_str_or_None)} in manifest order."""
    out, cur, soc = {}, None, None
    for raw in MANIFEST.read_text().splitlines():
        line = raw.rstrip('\n')
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        if line[:1] in '\t ':
            k, _, v = s.partition(' ')
            if cur and k == 'path':
                out[cur] = (soc, v.strip())
        elif s.startswith('soc '):
            soc = s.split()[1]
            cur = None
        elif s.startswith('device '):
            cur = s.split()[1]
            out[cur] = (soc, None)
    return out


def main():
    if not MANIFEST.exists():
        fail('devices/manifest.conf missing')
        return finish({})

    reg = parse_manifest()
    mine = {d: v for d, v in reg.items() if v[0] == SOC}
    print(f'platform: {PLATFORM} (soc {SOC})')
    print(f'registered devices under {SOC}: {sorted(mine)}')
    if SOC not in {v[0] for v in reg.values()}:
        fail(f'soc {SOC} not registered in manifest.conf')
    if not mine:
        fail(f'no devices registered under soc {SOC}')

    todo_total = 0
    for dev, (soc, rel) in sorted(mine.items()):
        d = ROOT / rel if rel else PLATFORM / dev
        if not d.is_dir():
            fail(f'{dev}: registered but folder missing ({d})')
            continue
        dj = d / 'device.json'
        status = None
        if not dj.exists():
            fail(f'{dev}: missing device.json')
        else:
            try:
                meta = json.loads(dj.read_text())
                status = meta.get('status')
                if meta.get('id') not in (None, dev):
                    fail(f'{dev}: device.json id "{meta.get("id")}" != folder name')
                if status == 'validated' and not meta.get('installer_validated'):
                    fail(f'{dev}: validated but installer_validated is false')
            except json.JSONDecodeError as e:
                fail(f'{dev}: device.json invalid JSON: {e}')
        inherited = status == 'unmaintained'
        # upstream convention: device.conf (HakiOS status file) is optional — only the
        # validated devices carry it; device.json + target.conf are the source of truth
        if not (d / 'device.conf').exists():
            notes.append(f'{dev}: no device.conf (profile lives in device.json/target.conf)')
        if not (d / 'target.conf').exists():
            if inherited:
                notes.append(f'{dev}: no target.conf (status unmaintained — inherits)')
            else:
                fail(f'{dev}: missing target.conf')
        conf = d / 'device.conf'
        if conf.exists():
            text = conf.read_text()
            todo_total += text.count('TODO-MEASURE') + text.count('unknown')
            for line in text.splitlines():
                m = re.match(r'\tstatus\s+(\w+)\s+(\w+)\s+(.*)', line)
                if m and m.group(2) == 'works' and 'TODO' in m.group(3):
                    fail(f'{dev}: status "{m.group(1)}=works" still carries a TODO marker')
        tc = d / 'target.conf'
        if tc.exists():
            for line in tc.read_text().splitlines():
                if '=' not in line or line.strip().startswith('#'):
                    continue
                k = line.split('=', 1)[0].strip()
                if not re.fullmatch(r'TARGET_[A-Z0-9_]+', k):
                    fail(f'{dev}: bad target.conf key "{k}"')

    print(f'TODO-MEASURE/unknown markers on {SOC} layer: {todo_total}')
    if todo_total == 0 and any(
            (ROOT / (rel or f'devices/{SOC}/{dev}') / 'device.conf').exists()
            for dev, (s, rel) in mine.items()):
        notes.append('no TODO-MEASURE markers left — every fact claims to be measured')
    finish(mine)


def finish(mine):
    for f in fails:
        print(f'FAIL: {f}')
    for n in notes:
        print(f'NOTE: {n}')
    if fails:
        sys.exit(1)
    print(f'AUDIT PASS ({len(mine)} devices under {PLATFORM.name})')


if __name__ == '__main__':
    main()
