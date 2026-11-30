import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
R=[("<b>Saif-ul-Malook / Saifullah Lake</b> (optional): not the Saif-ul-Malook in Naran. Visit depends on road and weather.","<b>Saifullah Lake</b> (optional): visit depends on road and weather."),
("Morning · Transfer by Prado jeeps (about 6 people per jeep)","Morning · Prado jeep safari (about 6 people per jeep · jeep charges included)"),
("<li>Prado jeeps for Ushu and Mahodand</li>","<li>Prado jeep charges for Ushu Forest and Mahodand Lake</li>"),
("'Prado jeep safari to Ushu and Mahodand'","'Prado jeep safari to Ushu and Mahodand (included)'"),
('<div class="photo" style="height:70mm;margin-bottom:4mm"><img src="img/7.jpg"','<div class="photo" style="height:64mm;margin-bottom:4mm"><img src="img/7.jpg"'),
('<div class="photo" style="height:70mm;margin-bottom:4mm"><img src="img/8.jpg"','<div class="photo" style="height:64mm;margin-bottom:4mm"><img src="img/8.jpg"')]
miss=[a for a,b in R if a not in s]
if miss: print("MISSING",miss); sys.exit(1)
for a,b in R: s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s); print("ok")
