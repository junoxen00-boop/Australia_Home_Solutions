"""Generate a deployment-ready copy with absolute SEO URLs. Python standard library only."""
import argparse, json, posixpath, re, shutil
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
def clean(rel):
    rel=rel[:-5] if rel.endswith('.html') else rel
    return '/' if rel=='index' else '/'+(rel[:-5] if rel.endswith('/index') else rel)
def links(html,reldir):
    def fix(m):
        val=m.group(2)
        if re.match(r'(https?:|mailto:|tel:|data:|#|/)',val): return m.group(0)
        path,_,frag=val.partition('#');path,q,query=path.partition('?')
        target=posixpath.normpath(posixpath.join(reldir,path))
        new=clean(target) if target.endswith('.html') else '/'+target
        return f'{m.group(1)}="{new}{q}{query}{"#"+frag if frag else ""}"'
    return re.sub(r'(href|src)="([^"]+)"',fix,html)
skip={'release','.git','node_modules',out.name}
for path in sorted(p for p in root.rglob('*.html') if not skip & set(p.relative_to(root).parts)):
    rel=path.relative_to(root).as_posix();url=base+clean(rel);html=path.read_text(encoding='utf-8');image=base+'/assets/'+('hero.webp' if path.name=='index.html' else 'bedroom.webp' if path.name=='homes.html' else 'support.webp' if path.name=='accessible-construction.html' else 'logo.png')
    def schema(m):
        obj=json.loads(m.group(1))
        def walk(x):
            if isinstance(x,list): return [walk(v) for v in x]
            if isinstance(x,dict):
                x={k:walk(v) for k,v in x.items()}
                if x.get('@id','').startswith('#'):x['@id']=base+'/'+x['@id']
                for k in ('item','url'):
                    if isinstance(x.get(k),str) and x[k].endswith('.html'):x[k]=base+clean(x[k])
                if x.get('@type')=='Organization':x.update(url=base+'/',logo=base+'/assets/logo.png')
                if x.get('@type')=='WebSite':x['url']=base+'/'
                if x.get('@type')=='WebPage':x.update(url=url,**{'@id':url+'#webpage'})
                return x
            return x
        return '<script type="application/ld+json">'+json.dumps(walk(obj),ensure_ascii=False).replace('</','<\\/')+'</script>'
    html=re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,html,flags=re.S)
    html=html.replace('</head>',f'<link rel="canonical" href="{escape(url,quote=True)}"><meta property="og:url" content="{escape(url,quote=True)}"><meta property="og:image" content="{escape(image,quote=True)}"><meta name="twitter:image" content="{escape(image,quote=True)}"></head>')
    html=links(html,posixpath.dirname(rel))
    (out/rel).parent.mkdir(parents=True,exist_ok=True);(out/rel).write_text(html,encoding='utf-8');SubElement(SubElement(tree,'{'+ns+'}url'),'{'+ns+'}loc').text=url
ElementTree(tree).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n',encoding='utf-8')
print('Release generated:',out)
