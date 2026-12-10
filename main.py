"""Validate fictional source attribution records for required origin, revision, usage and notice metadata; never certify legal reuse permission."""
import argparse
import json
from pathlib import Path
from collections import Counter, defaultdict, deque
from decimal import Decimal
from datetime import datetime, timezone
import re


def require(ok, message):
    if not ok:
        raise ValueError(message)


def obj(value, keys):
    require(isinstance(value, dict) and set(value) == set(keys.split()), 'invalid fields')
    return value


def arr(value, limit=10000):
    require(isinstance(value, list) and len(value) <= limit, 'invalid list')
    return value


def integer(value, low=0, high=10**12):
    require(type(value) is int and low <= value <= high, 'invalid integer')
    return value


def label(value):
    require(isinstance(value, str) and 0 < len(value) <= 128 and bool(value.strip()), 'invalid label')
    return value


def stamp(value):
    require(isinstance(value, str) and len(value) <= 64, 'invalid timestamp')
    d = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(d.tzinfo is not None and d.utcoffset() is not None, 'timezone required')
    return d.astimezone(timezone.utc)

def analyze(p):
    obj(p,'sources'); seen=set(); findings=[]
    for s in arr(p['sources']):
        obj(s,'id repository revision usage notice'); i=label(s['id']); require(i not in seen,'duplicate source'); seen.add(i)
        repo=s['repository']; require(isinstance(repo,str) and re.fullmatch(r'[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+',repo),'invalid repository'); require(repo.split('/')[1] not in ('.','..'),'invalid repo')
        require(s['usage'] in ('reference','dependency','copied'),'invalid usage')
        for k in ('revision','notice'): require(s[k] is None or isinstance(s[k],str) and len(s[k])<=500,'invalid metadata')
        missing=[]
        if not isinstance(s['revision'],str) or not re.fullmatch(r'[0-9a-f]{40}',s['revision']): missing.append('pinned_revision')
        if s['usage']!='reference' and (not s['notice'] or not s['notice'].strip()): missing.append('notice')
        if missing: findings.append({'id':i,'missing':missing})
    return {'sources':len(seen),'complete_metadata':len(seen)-len(findings),'findings':findings,'redistribution_cleared':False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        require(args.input.is_file(), 'regular file required')
        with args.input.open('rb') as f:
            data = f.read(2_000_001)
        require(len(data) <= 2_000_000, 'input too large')
        print(json.dumps(analyze(json.loads(data)), indent=2, allow_nan=False))
    except (ValueError, TypeError, OSError, OverflowError, RecursionError):
        parser.exit(2, 'Invalid input\n')


if __name__ == '__main__':
    main()
