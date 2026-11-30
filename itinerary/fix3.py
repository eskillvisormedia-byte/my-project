import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
R=[("<title>Swat Winter Escape · Explora.pk</title>","<title>Frost Trail 2026 · Explora.pk</title>"),
('<h1 class="display">Swat Winter<br>Escape</h1>','<h1 class="display">Frost Trail<br>2026</h1>'),
('<div class="eyebrow">Group Winter Tour · 3 Days / 2 Nights</div>','<div class="eyebrow">Swat Valley · Group Winter Tour · 3 Days / 2 Nights</div>')]
miss=[a for a,b in R if a not in s]
if miss: print("MISSING",miss); sys.exit(1)
for a,b in R: s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s); print("ok")
