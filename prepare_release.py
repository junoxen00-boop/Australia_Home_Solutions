"""Generate a deployment-ready copy with absolute SEO URLs. Python standard library only."""
import argparse, json, re, shutil
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
from xml.etree.ElementTree import Element, SubElement, ElementTree, register_namespace
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--domain',required=True,help='Verified HTTPS origin, e.g. https://your-domain.com.au')
parser.add_argument('--output',default='release')
a=parser.parse_args(); root=Path(__file__).resolve().parent; out=Path(a.output).resolve(); u=urlsplit(a.domain)
if u.scheme!='https' or not u.hostname or '.' not in u.hostname or u.username or u.password or u.port or u.path not in ('','/') or u.query or u.fragment: parser.error('Use a verified HTTPS domain, without a path or port.')
if out.exists(): parser.error('Output directory must not already exist.')
base=f'https://{u.hostname}';out.mkdir(parents=True);shutil.copytree(root/'assets',out/'assets')
for name in ('style.css','app.js'):shutil.copy2(root/name,out/name)
ns='http://www.sitemaps.org/schemas/sitemap/0.9';register_namespace('',ns);tree=Element('{'+ns+'}urlset')
for path in sorted(root.glob('*.html')):
    url=base+('/' if path.name=='index.html' else '/'+path.name);html=path.read_text(encoding='utf-8');image=base+'/assets/'+('hero.webp' if path.name=='index.html' else 'bedroom.webp' if path.name=='sda-accommodation.html' else 'support.webp' if path.name=='accessible-construction.html' else 'logo.png')
    def schema(m):
        obj=json.loads(m.group(1))
        def walk(x):
            if isinstance(x,list): return [walk(v) for v in x]
            if isinstance(x,dict):
                x={k:walk(v) for k,v in x.items()}
                if x.get('@id','').startswith('#'):x['@id']=base+'/'+x['@id']
                if x.get('@type')=='Organization':x.update(url=base+'/',logo=base+'/assets/logo.png')
                if x.get('@type')=='WebSite':x['url']=base+'/'
                if x.get('@type')=='WebPage':x.update(url=url,**{'@id':url+'#webpage'})
                return x
            return x
        return '<script type="application/ld+json">'+json.dumps(walk(obj),ensure_ascii=False).replace('</','<\\/')+'</script>'
    html=re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,html,flags=re.S)
    html=html.replace('</head>',f'<link rel="canonical" href="{escape(url,quote=True)}"><meta property="og:url" content="{escape(url,quote=True)}"><meta property="og:image" content="{escape(image,quote=True)}"><meta name="twitter:image" content="{escape(image,quote=True)}"></head>')
    html=html.replace('href="index.html"','href="/"').replace('href="index.html#','href="/#')
    (out/path.name).write_text(html,encoding='utf-8');SubElement(SubElement(tree,'{'+ns+'}url'),'{'+ns+'}loc').text=url
ElementTree(tree).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n',encoding='utf-8')
print('Release generated:',out)
