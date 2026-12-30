import re,json,sys
src=sys.argv[1]
s=open(src,encoding='utf-8').read()
# split into tags / text, skipping script+style bodies
tok=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)',s,flags=re.S)
strings=[]
for t in tok:
    if t.startswith('<'):
        if t.startswith(('<script','<style','<!--')): continue
        for m in re.finditer(r'\b(alt|title|aria-label|placeholder)="([^"]*)"',t):
            strings.append(m.group(2))
        if t.startswith('<meta') and re.search(r'(name|property)="(description|og:title|og:description|claude:search|twitter:title|twitter:description)"',t):
            m=re.search(r'content="([^"]*)"',t)
            if m: strings.append(m.group(1))
    elif t.strip(): strings.append(t.strip())
u=list(dict.fromkeys(strings))
skip=re.compile(r'^[\W\dIVXLC]*$')
u=[x for x in u if not skip.match(x)]
json.dump(u,open('/home/claude/tr/strings.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(u),sum(map(len,u)))
