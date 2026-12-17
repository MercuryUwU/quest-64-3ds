import sys, re, glob
src_dir, names_file, out = sys.argv[1:4]
names = open(names_file).read().split()
text = {f: open(f).read() for f in sorted(glob.glob(src_dir + '/funcs_*.c'))}
res = ['// French Vanilla variants: these functions recompiled from the ROM with Merrow\'s FV code changes.',
       '#include "recomp.h"', '#include "funcs.h"', '']
for n in names:
    pat = re.compile(r'^RECOMP_FUNC void ' + n + r'\(.*?^;?\}\n', re.S | re.M)
    hits = [m.group(0) for t in text.values() for m in [pat.search(t)] if m]
    assert len(hits) == 1, n
    body = hits[0].replace('RECOMP_FUNC void ' + n + '(', 'RECOMP_FUNC void ' + n + '_fv(', 1)
    res.append(body)
open(out, 'w').write('\n'.join(res))
print('extracted', len(names))
