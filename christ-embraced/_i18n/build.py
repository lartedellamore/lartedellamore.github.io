import re,json,sys,glob,os
REPO='/home/claude/lartedellamore.github.io/christ-embraced/'
U=json.load(open('/home/claude/tr/strings.json',encoding='utf-8'))
LANGS=[('en','en','English','EN'),('nl','nl','Nederlands','NL'),('es','es','Español','ES'),('zh','zh-Hans','中文','中文'),('ja','ja','日本語','日本語')]
BASE='https://lartedellamore.github.io/christ-embraced/'
CFG={
 'es':dict(rules=[(r'^Film, (\d+)$',r'Película, \1'),(r'^Room ([IVX]+)$',r'Sala \1'),(r'^Part ([IVX]+)$',r'Parte \1'),(r'Doctor since (\d+)',r'Doctor desde \1'),(r'^CCC (.+)$',r'CIC \1'),(r'c\. ',r'h. ')],comma=', ',css=''),
 'zh':dict(rules=[(r'^Film, (\d+)$',r'电影，\1年'),(r'^Room ([IVX]+)$',r'第 \1 厅'),(r'^Part ([IVX]+)$',r'第 \1 部分'),(r'Doctor since (\d+)',r'\1年册封圣师'),(r'^CCC (.+)$',r'《天主教教理》\1'),(r'c\. ',r'约')],comma='，',
   css='html{--serif:"EB Garamond","Songti SC","STSong","Noto Serif CJK SC","Source Han Serif SC","SimSun",serif;--display:"Cormorant Garamond","Songti SC","STSong","Noto Serif CJK SC","Source Han Serif SC","SimSun",serif;--label:"Cormorant SC","Songti SC","STSong","Noto Serif CJK SC","SimSun",serif}body *{font-style:normal!important}'),
 'ja':dict(rules=[(r'^Film, (\d+)$',r'映画（\1年）'),(r'^Room ([IVX]+)$',r'第 \1 室'),(r'^Part ([IVX]+)$',r'第 \1 部'),(r'Doctor since (\d+)',r'\1年に教会博士'),(r'^CCC (.+)$',r'カテキズム \1'),(r'c\. (\d+)',r'\1年頃')],comma='、',
   css='html{--serif:"EB Garamond","Hiragino Mincho ProN","Yu Mincho","Noto Serif CJK JP","Source Han Serif JP",serif;--display:"Cormorant Garamond","Hiragino Mincho ProN","Yu Mincho","Noto Serif CJK JP","Source Han Serif JP",serif;--label:"Cormorant SC","Hiragino Mincho ProN","Yu Mincho","Noto Serif CJK JP",serif}body *{font-style:normal!important}'),
}
SWCSS='<style id="langcss">details.lang{background:var(--paper);z-index:9}details.lang:hover{background:var(--paper)}details.lang summary{list-style:none;cursor:pointer}details.lang summary::-webkit-details-marker{display:none}details.lang div{position:absolute;right:-1px;top:100%;margin-top:6px;background:var(--paper);border:1px solid var(--gold);display:grid;min-width:9em}details.lang div a{padding:10px 14px;text-decoration:none;color:var(--ink);white-space:nowrap;letter-spacing:.04em;font:500 17px var(--serif);text-transform:none}details.lang div a:hover{background:var(--lapis)}</style>'
def switcher(cur):
    root='' if cur=='en' else '../'
    links=''.join('<a href="%s" hreflang="%s" lang="%s">%s</a>'%((root or './') if c=='en' else root+c+'/',h,h,n) for c,h,n,s in LANGS if c!=cur)
    me=[l for l in LANGS if l[0]==cur][0]
    return '<details class="lang"><summary lang="%s" aria-label="Language">%s</summary><div>%s</div></details>'%(me[1],me[3],links)
def common(s,cur):
    s=re.sub(r'<a class="lang"[^>]*>[^<]*</a>|<details class="lang">.*?</details>',lambda m:switcher(cur),s,count=1,flags=re.S)
    s=s.replace("querySelectorAll('a.lang')","querySelectorAll('.lang a')")
    s=re.sub(r'<link href="[^"]*" hreflang="[^"]*" rel="alternate"/>\n?','',s)
    alts=''.join('<link href="%s%s" hreflang="%s" rel="alternate"/>\n'%(BASE,'' if c=='en' else c+'/',h) for c,h,n,_ in LANGS)
    s=s.replace('<meta charset',alts+'<meta charset',1) if '<meta charset' in s else s.replace('<title>',alts+'<title>',1)
    s=re.sub(r'<style id="langcss">.*?</style>','',s,flags=re.S).replace('</head>',SWCSS+'</head>',1)
    return s
def load(lang):
    m={};x={}
    for f in sorted(glob.glob('/home/claude/tr/%s[0-9].txt'%lang)):
        for line in open(f,encoding='utf-8'):
            line=line.rstrip('\n')
            if not line.strip(): continue
            k,v=line.split('|',1)
            if k.startswith('='): x[k[1:]]=v
            else: m[U[int(k)]]=v
    m.update({k:v for k,v in x.items() if k not in m})
    return m
def make_tr(lang):
    m=load(lang);cfg=CFG[lang]
    def tr(s,depth=0):
        if s in m: return m[s]
        for sep,join in ((' · ',' · '),(', ',cfg['comma'])):
            if sep in s and depth<2 and len(s)<90:
                parts=s.split(sep); out=[tr(p,depth+1) for p in parts]
                if out!=parts: return join.join(out)
        mm=re.match(r'^([IVX]+) (.+)$',s)
        if mm and mm.group(2) in m: return mm.group(1)+' '+m[mm.group(2)]
        t=s
        for a,b in cfg['rules']:
            if re.search(a,t): t=re.sub(a,b,t)
        return t
    return tr
def build(lang,hl):
    s=open(REPO+'index.html',encoding='utf-8').read()
    tr=make_tr(lang); same=[]
    tok=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)',s,flags=re.S)
    out=[]
    def T(x):
        y=tr(x)
        if y==x and re.search('[A-Za-z]{3}',x): same.append(x)
        return y
    for t in tok:
        if t.startswith('<'):
            if not t.startswith(('<script','<style','<!--')):
                t=re.sub(r'\b(alt|title|aria-label|placeholder)="([^"]*)"',lambda m:'%s="%s"'%(m.group(1),T(m.group(2)).replace('"','&quot;')),t)
                if t.startswith('<meta') and re.search(r'(name|property)="(description|og:title|og:description|claude:search|twitter:title|twitter:description)"',t):
                    t=re.sub(r'content="([^"]*)"',lambda m:'content="%s"'%T(m.group(1)).replace('"','&quot;'),t)
            out.append(t)
        elif t.strip():
            c=t.strip(); i=t.index(c); out.append(t[:i]+T(c)+t[i+len(c):])
        else: out.append(t)
    s=''.join(out)
    s=s.replace('<html lang="en">','<html lang="%s">'%hl,1)
    s=s.replace('url(fonts/','url(../fonts/').replace('src="art/','src="../art/').replace('href="links/','href="../links/')
    mc={'es':'es','zh':'cn','ja':'gp'}[lang]
    s=s.replace('href="https://www.miracolieucaristici.org/en/liste/list.html"','href="https://www.miracolieucaristici.org/%s/Liste/list.html"'%mc)
    s=common(s,lang)
    if CFG[lang]['css']: s=s.replace('</head>','<style>%s</style></head>'%CFG[lang]['css'],1)
    os.makedirs(REPO+lang,exist_ok=True)
    open(REPO+lang+'/index.html','w',encoding='utf-8').write(s)
    return list(dict.fromkeys(same))
if __name__=='__main__':
    for lang in sys.argv[1:]:
        if lang in('en','nl'):
            p=REPO+('' if lang=='en' else 'nl/')+'index.html'
            s=open(p,encoding='utf-8').read(); open(p,'w',encoding='utf-8').write(common(s,lang)); continue
        hl=[l[1] for l in LANGS if l[0]==lang][0]
        same=build(lang,hl)
        print(lang,'unchanged:',len(same)); print(' | '.join(same))
