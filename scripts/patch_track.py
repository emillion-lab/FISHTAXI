# FT-TRACK-V2: sendBeacon с application/json се блокира от CORS (ACAO *),
# а редизайнът от 11.11.2026 изпусна събитието pageview. Идемпотентен.
import io, re

def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='').write(s)

s = rd('lib/app-core.js')
if 'FT-TRACK-V2' in s:
    print('app-core.js: вече е приложен')
else:
    old = "new Blob([p],{type:'application/json'})"
    assert s.count(old) == 1, 'anchor beacon'
    s = s.replace(old, "new Blob([p],{type:'text/plain'})")
    s, n = re.subn(r'(?m)^(F\.track=function\(ev\).*)$',
                   lambda m: m.group(1) + "\nF.track('pageview'); /* FT-TRACK-V2 */", s)
    assert n == 1, 'anchor track'
    wr('lib/app-core.js', s)
    print('app-core.js: OK')

for f in ('index.html', 'app.html'):
    h = rd(f)
    if 'lib/app-core.js?v=8"' in h:
        wr(f, h.replace('lib/app-core.js?v=8"', 'lib/app-core.js?v=9"'))
        print(f + ': v=9')
    else:
        print(f + ': без промяна')
