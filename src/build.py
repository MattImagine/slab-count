import json
s=open('src.html').read()
j=open('jsqr.min.js').read()
assert '</script' not in j.lower()
h=json.load(open('horus.json'))
s=s.replace('/*JSQR*/',j,1).replace('/*HORUS*/{}',json.dumps(h,separators=(',',':')),1)
open('index.html','w').write(s);print(len(s))
