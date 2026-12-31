"""Count how much of Alabama's 16 findings appears in other bills. Usage: python3 -I wordmatch.py FOLDER (needs pdftotext)."""
import re,subprocess,sys
G=sys.argv[1].rstrip('/')+'/'   # folder with the bill PDFs named in original/manifest.json
def txt(f): return subprocess.run(['pdftotext','-layout',G+f,'-'],capture_output=True,text=True).stdout
def clean(t):
    o=[]
    for l in t.replace('\f','\n').split('\n'):
        if re.match(r'^\s*(Page \d+|SB\d+|HB\d+|LSB .*|H\.F\. \d+|-\d+-.*|DRS.*|Page \d+ .*|General Assembly Of North Carolina.*)\s*$',l): continue
        l=re.sub(r'^\s{0,8}\d{1,2}\s','',l)
        l=re.sub(r'\s{2,}\d{1,2}$','',l)
        o.append(l.strip())
    return re.sub(r'(\w)-\n+(\w)',r'\1-\2','\n'.join(x for x in o if x))
def words(t):
    t=t.lower().replace('’',"'"); t=re.sub(r"'",'',t)
    t=re.sub(r'\(\d{1,2}\)|\([a-z]\)|(?m:^\d{1,2}\.\s)|(?m:^[a-z]\.\s)',' ',t)
    return re.findall(r'[a-z0-9]+',t)
def cover(a,b,n=5):
    s={tuple(b[i:i+n]) for i in range(len(b)-n+1)}; hit=[0]*len(a)
    for i in range(len(a)-n+1):
        if tuple(a[i:i+n]) in s:
            for k in range(i,i+n): hit[k]=1
    return hit
A=clean(txt('alabama-act-2022.pdf')); i=A.find('(1) The sex'); j=A.find('Section 3',i); f=A[i:j]
P=re.split(r'\n?\((\d{1,2})\)\s',f)[1:]; F=[(int(P[k]),words(P[k+1])) for k in range(0,len(P),2)]
print('findings',len(F),'words',sum(len(w) for _,w in F))
for n in ['iowa-hf2272-2020','iowa-hf193-2021','north-carolina-s514-2021','alabama-sb219-2020','alabama-sb219-2020-engrossed','alabama-hb1-2021','alabama-sb10-2021','alabama-hb266-2022']:
    b=words(clean(txt(n+'.pdf'))); per=[]; tot=0
    for k,w in F:
        h=sum(cover(w,b)); tot+=h; per.append(f'{k}:{round(100*h/len(w))}')
    T=sum(len(w) for _,w in F); print(n,tot,round(100*tot/T,1),' '.join(per))
