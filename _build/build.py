# Daily Pulse / Trend Alyoum site builder (rebuilt 17 Dec 2026 after workspace loss).
# Reads articles.json, writes article pages for the given slugs and regenerates
# index pages, sitemap.xml and RSS feeds in ~/news.
import json, html, os, datetime, email.utils
REPO=os.path.expanduser('~/news')
BASE='https://mufeedo-site.github.io/news'
CSS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'site.css.txt'),encoding='utf-8').read()
L={
 'ar':dict(dir='rtl',site='تريند اليوم',home='الرئيسية',latest='آخر الأخبار',srclbl='المصادر',readalso='اقرأ أيضًا',
    foot=['<a href="about.html">من نحن</a><a href="privacy.html">سياسة الخصوصية</a><a href="contact.html">اتصل بنا</a>','<p>تريند اليوم 2026</p>'],
    idx_title='أخبار وأسعار اليوم بمصادر موثقة | تريند اليوم',idx_h1='أخبار وأسعار اليوم بمصادر موثقة',locale='ar_EG',nav='<a href="../ar/index.html">عربي</a><a href="../en/index.html">English</a>'),
 'en':dict(dir='ltr',site='Daily Pulse',home='Home',latest='Latest',srclbl='Sources',readalso='Read next',
    foot=['<a href="about.html">About</a><a href="privacy.html">Privacy Policy</a><a href="contact.html">Contact</a>','<p>Daily Pulse 2026</p>'],
    idx_title='Daily news and prices, with sources | Daily Pulse',idx_h1='Daily news and prices, with sources',locale='en_US',nav='<a href="../ar/index.html">عربي</a><a href="../en/index.html">English</a>'),
}
GA=('<script async src="https://www.googletagmanager.com/gtag/js?id=G-7WKQKNZ3VE"></script>'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    'gtag("js",new Date());gtag("config","G-7WKQKNZ3VE");</script>')
E=lambda s: html.escape(s,quote=True)
def head(lang,title,desc,url,typ,twin_slug=None,og=None):
    t=L[lang]; oth='en' if lang=='ar' else 'ar'; og=og or title
    alt=''
    if twin_slug:
        alt=f'<link rel="alternate" hreflang="{oth}" href="{BASE}/{oth}/{twin_slug}.html"><link rel="alternate" hreflang="{lang}" href="{url}">'
    elif typ=='website':
        alt=f'<link rel="alternate" hreflang="{oth}" href="{BASE}/{oth}/index.html"><link rel="alternate" hreflang="{lang}" href="{url}">'
    return (f'<!doctype html><html lang="{lang}" dir="{t["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">{alt}'
      f'<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="{typ}">'
      f'<meta property="og:title" content="{E(og)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">'
      f'<meta property="og:site_name" content="{t["site"]}"><meta property="og:locale" content="{t["locale"]}"><meta name="twitter:card" content="summary">'
      f'<link rel="alternate" type="application/rss+xml" href="{BASE}/{lang}/feed.xml"><meta name="theme-color" content="#12303a">'
      f'<style>{CSS}</style>{GA}')
def article_page(a,others):
    lang=a['lang']; t=L[lang]; url=f"{BASE}/{lang}/{a['slug']}.html"
    ld=[{"@context":"https://schema.org","@type":"NewsArticle","headline":a['title'],
      "datePublished":a['pub_iso'],"dateModified":a['mod_iso'],"inLanguage":lang,
      "mainEntityOfPage":url,"author":{"@type":"Organization","name":t['site']},
      "publisher":{"@type":"Organization","name":t['site']},"articleSection":a['cat'],
      "citation":[u for _,u in a['sources']]},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":t['home'],"item":f"{BASE}/{lang}/index.html"},
      {"@type":"ListItem","position":2,"name":a['title'],"item":url}]}]
    h=head(lang,a['title']+' | '+t['site'],a['desc'],url,'article',a.get('twin'),og=a['title'])
    h+=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><!-- ADSENSE_SNIPPET_PLACEHOLDER --></head><body>'
    h+=f'<header><a class="logo" href="index.html">{t["site"]}</a><nav>{t["nav"]}</nav></header><main>'
    h+=f'<div class="bc"><a href="index.html">{t["home"]}</a> › {E(a["cat"])}</div><span class="cat">{E(a["cat"])}</span><h1>{E(a["title"])}</h1>'
    h+=f'<div class="src"><time datetime="{a["date_iso"]}">{E(a["date_display"])}</time></div>'
    for p in a['paras']: h+=f'<p>{E(p)}</p>'
    h+=f'<p class="src">{t["srclbl"]}: '+' | '.join(f'<a rel="noopener" href="{u}">{E(n)}</a>' for n,u in a['sources'])+'</p>'
    h+=f'<h2>{t["readalso"]}</h2><ul>'+''.join(f'<li><a href="{o["slug"]}.html">{E(o["title"])}</a></li>' for o in others)+'</ul></main>'
    h+=f'<footer>{t["foot"][0]}{t["foot"][1]}</footer></body></html>\n'
    return h
def index_page(lang,arts):
    t=L[lang]; url=f'{BASE}/{lang}/index.html'
    desc=(t['idx_h1']+': '+' '.join(a['title'] for a in arts[:3]))[:150]
    ld={"@context":"https://schema.org","@type":"WebSite","name":t['site'],"url":url,"inLanguage":lang}
    h=head(lang,t['idx_title'],desc,url,'website',og=t['idx_h1'])
    h+=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><!-- ADSENSE_SNIPPET_PLACEHOLDER --></head><body>'
    h+=f'<header><a class="logo" href="index.html">{t["site"]}</a><nav>{t["nav"]}</nav></header><main><h1>{t["latest"]}</h1>'
    for a in arts:
        d=a['paras'][0][:120]+'...'
        h+=f'<div class="card"><span class="cat">{E(a["cat"])}</span><br><a href="{a["slug"]}.html">{E(a["title"])}</a><div class="src">{E(d)}</div></div>'
    h+='</main><footer>'
    h+='<div class="footlinks">'+' · '.join(f'<a href="{a["slug"]}.html">{E(a["title"])}</a>' for a in arts)+'</div>'
    h+=f'{t["foot"][0]}{t["foot"][1]}</footer></body></html>\n'
    return h
def feed(lang,arts):
    t=L[lang]
    x=f'<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel><title>{t["site"]}</title><link>{BASE}/{lang}/index.html</link><description>{t["idx_h1"]}</description><language>{lang}</language>'
    for a in arts[:20]:
        u=f"{BASE}/{lang}/{a['slug']}.html"
        pd=email.utils.format_datetime(datetime.datetime.fromisoformat(a['pub_iso']))
        x+=f'<item><title>{E(a["title"])}</title><link>{u}</link><guid>{u}</guid><pubDate>{pd}</pubDate><description>{E(a["desc"])}</description></item>'
    return x+'</channel></rss>'
def sitemap(arts,today):
    out=['<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for lang in ('ar','en'):
        for a in [x for x in arts if x['lang']==lang]:
            tw=f'<xhtml:link rel="alternate" hreflang="{ "en" if lang=="ar" else "ar"}" href="{BASE}/{ "en" if lang=="ar" else "ar"}/{a["twin"]}.html"/>' if a.get('twin') else ''
            out.append(f'<url><loc>{BASE}/{lang}/{a["slug"]}.html</loc><lastmod>{today}</lastmod>{tw}</url>')
        for p in ('about','privacy','contact'):
            out.append(f'<url><loc>{BASE}/{lang}/{p}.html</loc><lastmod>{today}</lastmod></url>')
        out.append(f'<url><loc>{BASE}/{lang}/index.html</loc><lastmod>{today}</lastmod></url>')
    return ''.join(out)+'</urlset>'
def pick_others(arts,a,n=4):
    out=[]
    for o in arts:
        if o['slug']==a['slug'] or o['lang']!=a['lang']: continue
        out.append(o)
        if len(out)>=3: break
    for o in arts:
        if o['slug']==a['slug'] or o['lang']!=a['lang']: continue
        if o['cat']==a['cat'] and o not in out: out.append(o); break
    for o in arts:
        if len(out)>=n: break
        if o['slug']!=a['slug'] and o['lang']==a['lang'] and o not in out: out.append(o)
    return out[:n]
def main(new_slugs=None):
    arts=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'articles.json')))
    arts.sort(key=lambda a:(a['lang']!='ar',a.get('rank',999)))
    today=datetime.date.today().isoformat()
    written=[]
    for a in arts:
        if new_slugs is None or a['slug'] in new_slugs:
            others=pick_others(arts,a)
            p=f"{REPO}/{a['lang']}/{a['slug']}.html"
            open(p,'w',encoding='utf-8').write(article_page(a,others)); written.append(p)
    for lang in ('ar','en'):
        la=[a for a in arts if a['lang']==lang]
        open(f'{REPO}/{lang}/index.html','w',encoding='utf-8').write(index_page(lang,la)); written.append(f'{REPO}/{lang}/index.html')
        open(f'{REPO}/{lang}/feed.xml','w',encoding='utf-8').write(feed(lang,la)); written.append(f'{REPO}/{lang}/feed.xml')
    open(f'{REPO}/sitemap.xml','w',encoding='utf-8').write(sitemap(arts,today)); written.append(f'{REPO}/sitemap.xml')
    print('\n'.join(written))
if __name__=='__main__':
    import sys
    main(sys.argv[1:] or None)
