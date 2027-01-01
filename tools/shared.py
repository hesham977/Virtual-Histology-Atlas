#!/usr/bin/env python3
"""Compare the files that the four atlases have in common, and copy them from one atlas to the others.

Keep the four repositories side by side in one folder, then:
  python3 tools/shared.py                            list the files that differ
  python3 tools/shared.py --copy shared/review.js    copy this atlas's version to the other three
The ?v=... marks belong to each atlas: they are ignored in the comparison and kept when copying.
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
NAMES = ['Anatomy-Atlas', 'Virtual-Histology-Atlas', 'Virtual-Embryology-Atlas', 'Virtual-Radiology-Atlas']
FILES = ['shared/review.js', 'shared/class.js', 'shared/offline.js', 'shared/appcheck.js', 'sw.js', 'account.js', 'firebase-config.js', 'top.css', 'phone.js', 'tools/build_pages.py', 'tools/shared.py']
MARK = re.compile(r"(?<=\?v=)[\w.]+")
read = lambda p: p.read_bytes().decode('utf-8')


def main():
    repos = [HERE.parent / n for n in NAMES if (HERE.parent / n).is_dir()]
    if '--copy' in sys.argv:
        for name in sys.argv[sys.argv.index('--copy') + 1:]:
            if name not in FILES:
                sys.exit(f'{name} is not a shared file')
            src = read(HERE / name)
            for r in repos:
                f = r / name
                if r == HERE or not f.exists():      # a file that an atlas does not have is not added to it
                    continue
                marks = MARK.findall(read(f))
                if len(marks) != len(MARK.findall(src)):
                    print(f'NOT copied, the ?v= marks differ: {f}')
                    continue
                it = iter(marks)
                f.write_bytes(MARK.sub(lambda m: next(it), src).encode('utf-8'))
                print('copied', f)
        return 0
    bad = 0
    for name in FILES:
        have = {r.name: MARK.sub('', read(r / name)) for r in repos if (r / name).exists()}
        if len(set(have.values())) > 1:
            bad += 1
            print('DIFFERENT', name, '|', ', '.join(have))
        else:
            print('same     ', name, '|', len(have), 'atlases')
    return bad > 0


if __name__ == '__main__':
    sys.exit(main())
