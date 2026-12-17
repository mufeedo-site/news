# Rebuild articles.json from the published HTML in ~/news (recovery after workspace loss).
import json, re, html, os, glob
REPO=os.path.expanduser('~/news')
BASE='https://mufeedo-site.github.io/news'
STATIC={'about','contact','privacy','index'}

def txt(x): return html.unescape(x)

def parse_file(path, lang):
    s=open(path,encoding='utf-8').read()
    slug=os.path.basename(path)[:-5]
    title=txt(re.search(r'<h1>(.*?)</h1>',s,re.S).group(1))
    cat=txt(re.search(r'<span class="cat">(.*?)</span>',s).group(1))
    desc=txt(re.search(r'<meta name="description" content="(.*?)">',s).group(1))
    m=re.search(r'<time datetime="(.*?)">(.*?)</time>',s)
    date_iso=m.group(1); date_display=txt(m.group(2))
    i=s.find('<script type="application/ld+json">')+len('<script type="application/ld+json">')
    ld=json.loads(s[i:s.find('</script>',i)])
    pub=ld[0]['datePublished']; mod=ld[0]['dateModified']
    twin=None
    mt=re.search(r'<link rel="alternate" hreflang="(ar|en)" href="https://mufeedo-site.github.io/news/(ar|en)/(.*?)\.html">',s)
    for mm in re.finditer(r'<link rel="alternate" hreflang="(ar|en)" href="https://mufeedo-site.github.io/news/(ar|en)/(.*?)\.html">',s):
        if mm.group(1)!=lang: twin=mm.group(3)
    src=re.search(r'<p class="src">[^:]*: (.*?)</p>',s)
    sources=[(txt(n),u) for u,n in re.findall(r'<a rel="noopener" href="(.*?)">(.*?)</a>',src.group(1))] if src else []
    body=s[s.find('</time></div>')+len('</time></div>'):]
    body=body[:body.find('<p class="src">')]
    paras=[txt(p) for p in re.findall(r'<p>(.*?)</p>',body,re.S)]
    return dict(slug=slug,lang=lang,cat=cat,title=title,desc=desc,date_iso=date_iso,
                date_display=date_display,pub_iso=pub,mod_iso=mod,twin=twin,paras=paras,sources=sources)

arts=[]
for lang in ('ar','en'):
    for f in sorted(glob.glob(f'{REPO}/{lang}/*.html')):
        slug=os.path.basename(f)[:-5]
        if slug in STATIC: continue
        arts.append(parse_file(f,lang))
rank={}
for lang in ('ar','en'):
    idx=open(f'{REPO}/{lang}/index.html',encoding='utf-8').read()
    for i,sl in enumerate(re.findall(r'<div class="card"><span class="cat">.*?</span><br><a href="(.*?)\.html">',idx)):
        rank[(lang,sl)]=i
for a in arts: a['rank']=rank.get((a['lang'],a['slug']),999)
arts.sort(key=lambda a:(a['lang']!='ar',a['rank']))
json.dump(arts,open(os.path.join(os.path.dirname(__file__),'articles.json'),'w'),ensure_ascii=False,indent=1)
print('articles',len(arts),'ar',sum(1 for a in arts if a['lang']=='ar'),'en',sum(1 for a in arts if a['lang']=='en'))
print('sources total',sum(len(a['sources']) for a in arts),'empty sources',sum(1 for a in arts if not a['sources']))
print('empty paras',[a['slug'] for a in arts if not a['paras']][:5])
print('sample',arts[0]['slug'],arts[0]['pub_iso'],len(arts[0]['paras']))
