"""Offline operator-only inventory. No network, acquisition, data export or Git.
Run locally outside an AI session. Writes only sanitised metadata to stdout.
"""
import argparse
import csv
import hashlib
import os
import re
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

NAME = re.compile(
    r"EXP(0[012])_(?:[a-zA-Z0-9-]+_){0,6}(\d{8})_(\d{6}_\d{6})_"
    r"(complete|partial|incomplete|failed|aborted|interrupted)?_?"
    r"(packets|events|trials|summary|metrics|waveform|features|confusion)?"
    r"\.(csv|json|png|pdf|webp)", re.I)
FIELDS = "ref,experiment,date,source,relative_path_pattern,public_filename_alias,copy_bytes,copy_modified_date_utc,local_bytes,local_mtime,local_sha256,local_rows,protocol,planned_trials,validity,review"


def safe(path):
    info = path.lstat()
    return not (path.is_symlink() or getattr(info, 'st_file_attributes', 0)
                & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024))


def digest(path):
    # Raw bytes stay on this computer. No values are decoded or logged.
    h = hashlib.sha256()
    lines = 0
    end = b''
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
            lines += block.count(b'\n')
            end = block[-1:]
    # Single header, one physical record per line. Not a trial count.
    return h.hexdigest(), max(0, lines + int(end not in (b'', b'\n')) - 1)


def scan(root):
    root = Path(os.path.abspath(root))
    if not all(safe(p) for p in (*root.parents, root)):
        raise ValueError
    out = []
    for idx in ('00', '01', '02'):
        folder = root / ('experiment_' + idx)
        if not folder.exists():
            continue
        if not safe(folder):
            raise ValueError
        groups = {}
        for p in sorted(folder.iterdir()):
            m = NAME.fullmatch(p.name)
            if not m or m[1] != idx or not safe(p) or not p.is_file():
                continue
            before = p.stat()
            if before.st_nlink != 1:
                continue
            sha, rows = digest(p)
            after = p.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise ValueError
            date = datetime.strptime(m[2], '%Y%m%d').date().isoformat()
            tag = groups.setdefault((m[2], m[3]), len(groups) + 1)
            ext = m[6].lower()
            role = (m[5] or ('samples' if ext == 'csv' else 'plot')).lower()
            label = (m[4] or 'unknown').lower()
            alias = f'EXP{idx}_G{tag:03}_{label}_{role}.{ext}'
            out.append([f'L{len(out)+1:04}', 'EXP'+idx, date, 'local_scan',
                        f'pilot_data/experiment_{idx}/EXP{idx}_*.{ext}', alias,
                        '', '', before.st_size,
                        datetime.fromtimestamp(before.st_mtime, timezone.utc).isoformat(),
                        sha, rows if ext == 'csv' else '',
                        'REST/OPEN/CLOSE' if idx == '02' else 'REST/ACTIVATION',
                        '18' if idx == '02' else 'TBD', 'unverified',
                        'metadata_only_pending_review'])
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='Local pilot_data directory')
    args = parser.parse_args()
    try:
        records = scan(args.root)
    except (OSError, ValueError, OverflowError):
        sys.exit('Local check failed. No inventory released.')
    if not records:
        sys.exit('No matching local files. No inventory released.')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(FIELDS.split(','))
    writer.writerows(records)
