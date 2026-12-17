#!/usr/bin/env python3
"""Submit URLs to IndexNow (Bing/Yandex/Seznam/Naver). Usage: python3 indexnow.py slug1 slug2 ..."""
import sys, json, urllib.request, os
D=os.path.dirname(os.path.abspath(__file__))
KEY=open(os.path.join(D,'indexnow_key.txt')).read().strip()
BASE='https://mufeedo-site.github.io/news'
def main(args):
    arts=json.load(open(os.path.join(D,'articles.json'),encoding='utf-8'))
    by={a['slug']:a for a in arts}
    urls=[]
    for s in args:
        a=by.get(s)
        if not a: print('unknown slug',s); continue
        urls.append(f"{BASE}/{a['lang']}/{s}.html")
    body=json.dumps({"host":"mufeedo-site.github.io","key":KEY,"keyLocation":f"https://mufeedo-site.github.io/news/{KEY}.txt","urlList":urls}).encode()
    req=urllib.request.Request('https://api.indexnow.org/indexnow',data=body,headers={'Content-Type':'application/json; charset=utf-8'})
    try:
        r=urllib.request.urlopen(req,timeout=30); print('indexnow',r.status,len(urls),'urls')
    except urllib.error.HTTPError as e:
        print('indexnow HTTP',e.code,e.read()[:200])
    except Exception as e:
        print('indexnow error',e)
if __name__=='__main__': main(sys.argv[1:])
