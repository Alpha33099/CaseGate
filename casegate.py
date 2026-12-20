"""Flag new case collisions in the Git index, including directory prefixes."""
import argparse
import json
import subprocess
import sys
from collections import defaultdict
from unicodedata import normalize


def paths(ref=None):
    args = ['ls-files', '--cached', '-z'] if ref is None else [
        'ls-tree', '-rz', '--name-only', '--full-tree', '--end-of-options', ref]
    data = subprocess.check_output(['git', *args])
    return [s.decode('utf8', 'surrogateescape') for s in data.split(b'\0') if s]


def conflicts(names):
    groups = defaultdict(set)
    for path in names:
        prefix = []
        for part in path.split('/'):
            prefix.append(part)
            name = '/'.join(prefix)
            groups[normalize('NFC', name.casefold())].add(name)
    return {k: v for k, v in groups.items() if len(v) > 1}


def report(current, baseline):
    old = conflicts(baseline)
    return [{'paths': sorted(group), 'introduced': sorted(group - old.get(key, set()))}
            for key, group in sorted(conflicts(current).items())
            if group - old.get(key, set())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='ignore collisions already in this Git tree')
    args = parser.parse_args()
    try:
        baseline = paths(args.base) if args.base is not None else []
        rows = report(paths(), baseline)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(exc, file=sys.stderr)
        return 2
    print(json.dumps(rows, indent=2))
    return int(bool(rows))


if __name__ == '__main__':
    sys.exit(main())
