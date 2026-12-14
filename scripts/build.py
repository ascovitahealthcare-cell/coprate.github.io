"""Build crawlable static pages for GitHub Pages; no client router required."""
from pathlib import Path
import re,json,html,datetime
BUILD_DATE=datetime.date.today().isoformat()
root=Path(__file__).resolve().parents[1]
s=(root/'source/original-site.html').read_text()
main=re.search(r'<main id="app">(.*?)</main>',s,re.S)[1]
starts=list(re.finditer(r'^<div class="page"[^>]+>',main,re.M))
pages={}
for i,m in enumerate(starts):
 tag=m[0]; route=re.search(r'data-route="([^"]+)"',tag)[1]
 body=main[m.end():starts[i+1].start() if i+1<len(starts) else len(main)].strip()
 body=re.sub(r'</div>\s*$','',body)
 body=re.sub(r'<script\b[^>]*>.*?</script>','',body,flags=re.S)
 pages[route]={'title':html.unescape(re.search(r'data-title="([^"]+)"',tag)[1]),'desc':html.unescape(re.search(r'data-desc="([^"]+)"',tag)[1]),'body':body}
pages['/']['body']=(root/'source/home.html').read_text()
pages['/']['desc']='Nutraceutical and effervescent tablet manufacturer in Anand, Gujarat. Private label, contract manufacturing, formulation and packaging. Discuss your product and request a quote from Ascovita Healthcare.'
pages['/brands']={'title':'Our Brands — Ozylix & Ascofizz | Ascovita Healthcare','desc':'Explore Ozylix, Ascovita Healthcare’s consumer wellness brand, and Ascofizz, our demonstration storefront for brand launch and e-commerce services.','body':(root/'source/brands.html').read_text()}
pages['/contact']['body']=(root/'source/contact.html').read_text()
pages['/quality']={'title':'Manufacturing Quality & Documentation | Ascovita Healthcare','desc':'Review the licences, product specifications, testing and packaging documentation for your nutraceutical manufacturing project with Ascovita Healthcare in Anand.','body':(root/'source/quality.html').read_text()}
seo={
 '/':('Nutraceutical & Effervescent Manufacturer in India | Ascovita','Ascovita Healthcare manufactures nutraceuticals in Anand, Gujarat. Effervescent tablets, private label, contract manufacturing, formulation and packaging. Request a quote.'),
 '/services':('Nutraceutical Manufacturing Services in India | Ascovita','Explore private label, contract nutraceutical manufacturing, formulation, packaging and brand launch services from Ascovita Healthcare in Anand, Gujarat.'),
 '/b2b':('Nutraceutical Products & Private Label Catalogue | Ascovita','Explore Ascovita nutraceutical products and formats for private label, wholesale and distribution. Request product specifications, MOQ and manufacturing pricing.'),
 '/about':('About Ascovita Healthcare | Manufacturer in Anand, Gujarat','Meet Ascovita Healthcare, a nutraceutical manufacturer and brand development partner in Anand, Gujarat. Learn about the team, services and manufacturing approach.'),
 '/contact':('Contact Ascovita | Manufacturing & Brand Enquiries','Contact Amit for product development and manufacturing or Aamin for brand launch and business enquiries. Speak directly with Ascovita Healthcare in Anand, Gujarat.'),
 '/studio':('Nutraceutical Brand Launch & Development | Ascovita','Build your nutraceutical brand with Ascovita: formulation, manufacturing, packaging, brand identity, website and launch support. Discuss your project with our team.'),
 '/global-export':('Nutraceutical Export & Private Label Supply | Ascovita','Discuss international nutraceutical supply, private-label manufacturing, export packaging and documentation with Ascovita Healthcare in Anand, Gujarat, India.')
}
for r,(title,desc) in seo.items():pages[r].update(title=title,desc=desc)
css=re.search(r'<style>(.*?)</style>',s,re.S)[1]
(root/'assets/site.css').write_text(css+'\n'+(root/'source/redesign.css').read_text())
nav='''<header class="nav"><div class="wrap"><div class="nav-in"><a class="brand" href="/" aria-label="Ascovita Healthcare home"><img src="/assets/ascovita_logo.png" alt="Ascovita Healthcare" width="200" height="88"></a><nav class="nav-links" id="navlinks" aria-label="Main navigation">'''
for route,label in [('/','Home'),('/about','About'),('/services','Manufacturing'),('/b2b','Products & B2B'),('/quality','Quality'),('/studio','Brand Launch'),('/brands','Our Brands'),('/contact','Contact')]:
 nav+=f'<a href="{route if route=="/" else route+"/"}" data-nav="{route}"'+(' class="nav-studio"' if route=='/studio' else '')+f'>{label}</a>'
nav+='''<a class="nav-mobile-cta" href="/contact/">Request a quote ↗</a></nav><a class="btn nav-cta" href="/contact/">Get a quote <i>↗</i></a><button class="nav-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="navlinks"><span></span></button></div></div></header>'''
footer=(root/'source/footer.html').read_text()

def urls(t):
 def cv(m):
  v=m[1]; ps=v.split('/'); route=ps[0]; frag='/'.join(ps[1:]);return 'href="/'+(route+'/' if route else '')+('#'+frag if frag else '')+'"'
 t=re.sub(r'href="#/([^"\s]*)"',cv,t)
 return t.replace('./assets/','/assets/')
org={'@context':'https://schema.org','@graph':[{'@type':['Organization','LocalBusiness'],'@id':'https://www.ascovita.com/#organization','name':'Ascovita Healthcare','alternateName':'Ascovita','description':'Nutraceutical and effervescent tablet manufacturer in Anand, Gujarat, India, offering private label, white label and contract manufacturing, formulation, packaging, brand launch and export supply.','url':'https://www.ascovita.com/','logo':{'@type':'ImageObject','url':'https://www.ascovita.com/assets/ascovita_logo.png','width':346,'height':166},'image':'https://www.ascovita.com/assets/og-ascovita.jpg','hasMap':'https://maps.app.goo.gl/dbJuNnWAsDkqms7Z8','openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],'opens':'09:30','closes':'18:30'}],'areaServed':[{'@type':'Country','name':'India'},{'@type':'Place','name':'Worldwide'}],'knowsAbout':['Nutraceutical manufacturing','Effervescent tablet manufacturing','Private label supplements','White label supplements','Contract manufacturing','Supplement formulation','Tablets','Capsules','Softgels','Powders','Sachets','Supplement packaging','Nutraceutical export'],'founder':[{'@id':'https://www.ascovita.com/about/#amit-dantani'},{'@id':'https://www.ascovita.com/about/#aamin-ghachivahora'}],'employee':[{'@id':'https://www.ascovita.com/about/#amit-dantani'},{'@id':'https://www.ascovita.com/about/#aamin-ghachivahora'}],'telephone':'+91-98985-82650','email':'ascovitahealthcare@gmail.com','address':{'@type':'PostalAddress','streetAddress':'Near Rajshivalay Cinema','addressLocality':'Anand','addressRegion':'Gujarat','postalCode':'388001','addressCountry':'IN'},'brand':[{'@type':'Brand','name':'Ozylix','url':'https://www.ozylix.com/'}],'subjectOf':{'@type':'WebSite','name':'Ascofizz demo storefront','url':'https://www.ascofizz.com/'},'sameAs':['https://www.instagram.com/ascovita_healthcare','https://www.linkedin.com/company/ascovita-healthcare']}]}
org['@graph'][0]['contactPoint']=[
 {'@type':'ContactPoint','name':'Amit Dantani','contactType':'Product development and manufacturing','telephone':'+91-98985-82650','email':'ascovitahealthcare@gmail.com','availableLanguage':['English','Hindi','Gujarati']},
 {'@type':'ContactPoint','name':'Aamin Ghachivahora','contactType':'Brand launch and business enquiries','telephone':'+91-72658-84137','email':'ascovitaa@gmail.com','availableLanguage':['English','Hindi','Gujarati']}
]
people=[
 {'@type':'Person','@id':'https://www.ascovita.com/about/#amit-dantani','name':'Amit Dantani','jobTitle':'Founder','description':'Leads R&D, formulation, production and quality at Ascovita Healthcare.','worksFor':{'@id':'https://www.ascovita.com/#organization'},'telephone':'+91-98985-82650','email':'ascovitahealthcare@gmail.com','url':'https://www.ascovita.com/about/','knowsAbout':['Nutraceutical formulation','Nutraceutical manufacturing','Quality documentation']},
 {'@type':'Person','@id':'https://www.ascovita.com/about/#aamin-ghachivahora','name':'Aamin Ghachivahora','jobTitle':'Co-Founder & CEO','description':'Leads brand development, websites, e-commerce and marketing at Ascovita Healthcare.','worksFor':{'@id':'https://www.ascovita.com/#organization'},'telephone':'+91-72658-84137','email':'ascovitaa@gmail.com','url':'https://www.ascovita.com/about/','knowsAbout':['Brand launch','E-commerce','Digital marketing','Nutraceutical brand development']}]
org['@graph'].extend(people)
extras=json.loads((root/'source/page-extras.json').read_text())
srcset_images=['hero-manufacturing','manufacturing-new','development-new','packaging-new','export-new','hero-brand']
def faq_block(title,faqs):
 items=''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in faqs)
 return f'<section class="faq-section page-faq"><div class="wrap"><div class="split faq-layout"><div><p class="eyebrow">Frequently asked questions</p><h2 class="t-1">{html.escape(title)}</h2><a href="/contact/" class="text-link">Ask our team →</a></div><div class="faq-list">{items}</div></div></div></section>'
def related_block(links):
 cards=''.join(f'<a class="related-card" href="{h}"><strong>{html.escape(t)} <span aria-hidden="true">→</span></strong><span>{html.escape(d)}</span></a>' for h,t,d in links)
 return f'<section class="related-section" aria-label="Related pages"><div class="wrap"><p class="eyebrow">Keep exploring</p><div class="related-grid">{cards}</div></div></section>'
# Only claim brand ownership for Ozylix. Ascofizz is a demo, not a live consumer brand.
from urllib.parse import quote
products=json.loads((root/'source/products.json').read_text())
for route,p in pages.items():
 url='https://www.ascovita.com'+(route+'/' if route!='/' else '/')
 body=p['body']
 # Route every named Aamin link to the user-supplied Aamin number.
 body=re.sub(r'(https://wa[.]me/)919898582650([?]text=Hello%20Aamin)',r'\g<1>917265884137\2',body)

 replacements={'b2b_category_effervescent.webp':'hero-brand.webp','svc_private_label.webp':'packaging-new.webp','svc_white_label.webp':'packaging-new.webp','b2b_category_softgels.webp':'packaging-new.webp','svc_contract.webp':'manufacturing-new.webp','about_facility.webp':'manufacturing-new.webp','svc_development.webp':'development-new.webp','svc_packaging.webp':'packaging-new.webp','svc_brandlaunch.webp':'hero-brand.webp','hero-vertical.webp':'hero-manufacturing.webp','global_export.webp':'export-new.webp','svc_distribution.webp':'export-new.webp','svc_franchise.webp':'packaging-new.webp','instagram_stay_sharp_brand_launch.webp':'development-new.webp','instagram_fuel_every_adventure.webp':'hero-brand.webp'}
 for before,after in replacements.items():body=body.replace(before,after)
 # Generated service artwork describes capabilities; it is not documentary facility photography.
 body=re.sub(r'(<img[^>]*src="[^"]*(?:manufacturing|development|packaging|export)-new.webp"[^>]*alt=")[^"]*(")',r'\1Illustrative nutraceutical service visual\2',body)

 if route=='/b2b':
  gallery='<section class="product-section"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Real products from Ascovita</p><h2 class="t-1">Discover our <span class="grad">product range.</span></h2></div><p class="lede">Select a product to discuss availability,<br>private label and manufacturing.</p></div><div class="product-grid">'
  products=json.loads((root/'source/products.json').read_text())
  from urllib.parse import quote
  for product in products:
   name,asset,color=product['name'],product['image'],product['color']
   gallery+=f'<article class="product-tile"><a href="/contact/?product={quote(name)}"><div class="product-stage {color}"><img src="/assets/{asset}" alt="Real Ascovita {html.escape(name)} packaging" loading="lazy" width="600" height="600"></div><div class="product-label"><h3>{html.escape(name)}</h3><span aria-hidden="true">↗</span></div></a></article>'
  gallery+='</div><p class="range-note">Product specifications, pack size, formulation, MOQ and availability are confirmed by our team.</p></div></section>'
  body=body.replace('</section>','</section>'+gallery,1)
 if route=='/services':body=body.replace('</section>','</section><div class="wrap section-links" aria-label="Manufacturing services"><a href="#svc-privatelabel">Private label</a><a href="#svc-contract">Contract manufacturing</a><a href="#svc-development">Formulation</a><a href="#svc-design">Packaging</a></div>',1)
 if route!='/':body='<div class="wrap breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>'+html.escape({'/studio':'Brand Launch','/b2b':'Products & B2B','/global-export':'International buyers'}.get(route,route.strip('/').title()))+'</span></div>'+body
 if route=='/contact':
  body=body.replace('<div style="margin-top:26px">','<form id="enquiry-form" style="margin-top:26px">',1)
  body=body.replace('<button class="btn" id="f-send" type="button"','<button class="btn" id="f-send" type="submit"')
  body=body.replace('Please add your name and what you need.</p>\n        </div>','Please add your name and what you need.</p>\n        </form>')
 ex=extras.get(route)
 if ex:
  add=(faq_block(ex['faq_title'],ex['faqs']) if ex.get('faqs') else '')+related_block(ex['related'])
  last=body.rfind('<section')
  if route!='/contact' and last>0 and 'class="btn' in body[last:]:body=body[:last]+add+body[last:]
  else:body+=add
 # Responsive images: smaller files for phones, decoding off the main thread.
 def img(m):
  tag=m[0]
  k=re.search(r'src="/assets/([a-z-]+)\.webp"',tag)
  if k and k[1] in srcset_images and 'srcset=' not in tag:
   tag=tag.replace('src="/assets/'+k[1]+'.webp"','src="/assets/'+k[1]+'.webp" srcset="/assets/'+k[1]+'-800.webp 800w, /assets/'+k[1]+'.webp 1400w" sizes="(max-width:680px) 100vw, (max-width:1180px) 60vw, 700px"')
  if 'loading="lazy"' in tag and 'decoding=' not in tag:tag=tag.replace('<img','<img decoding="async"',1)
  return tag
 body=re.sub(r'<img\b[^>]*>',img,body)
 body=re.sub(r'<canvas\b[^>]*>.*?</canvas>','',body,flags=re.S)
 body=re.sub(r'<div class="art-cap"[^>]*>.*?</div>','',body,flags=re.S)
 schema=json.loads(json.dumps(org));schema['@graph'].append({'@type':{'/about':'AboutPage','/contact':'ContactPage','/b2b':'CollectionPage'}.get(route,'WebPage'),'@id':url+'#webpage','url':url,'name':p['title'],'description':p['desc'],'inLanguage':'en-IN','dateModified':BUILD_DATE,'isPartOf':{'@id':'https://www.ascovita.com/#website'},'about':{'@id':'https://www.ascovita.com/#organization'},'primaryImageOfPage':{'@type':'ImageObject','url':'https://www.ascovita.com/assets/og-ascovita.jpg'}})
 if route!='/404' and route!='/':
  label={'/studio':'Brand Launch','/b2b':'Products & B2B','/global-export':'International Supply','/quality':'Quality & Documentation'}.get(route,route.strip('/').title())
  schema['@graph'].append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://www.ascovita.com/'},{'@type':'ListItem','position':2,'name':label,'item':url}]})
 if route=='/services':
  for service,anchor in [('Private label nutraceutical manufacturing','svc-privatelabel'),('Contract nutraceutical manufacturing','svc-contract'),('Product formulation and development','svc-development'),('Packaging and labelling','svc-design')]:
   schema['@graph'].append({'@type':'Service','name':service,'serviceType':service,'url':url+'#'+anchor,'provider':{'@id':'https://www.ascovita.com/#organization'},'areaServed':[{'@type':'Country','name':'India'},{'@type':'Place','name':'Worldwide'}]})
 faqs=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',body,re.S)
 if route=='/b2b':
  schema['@graph'].append({'@type':'ItemList','name':'Ascovita nutraceutical product range','itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'Product','name':pr['name'],'image':'https://www.ascovita.com/assets/'+pr['image'],'brand':{'@type':'Brand','name':'Ascovita'},'manufacturer':{'@id':'https://www.ascovita.com/#organization'},'url':'https://www.ascovita.com/contact/?product='+quote(pr['name'])}} for i,pr in enumerate(products)]})
 if faqs:
  schema['@graph'].append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':html.unescape(q),'acceptedAnswer':{'@type':'Answer','text':html.unescape(a)}} for q,a in faqs]})
 schema['@graph'].append({'@type':'WebSite' ,'@id':'https://www.ascovita.com/#website','url':'https://www.ascovita.com/','name':'Ascovita Healthcare','inLanguage':'en-IN','publisher':{'@id':'https://www.ascovita.com/#organization'}})
 head=f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(p['title'])}</title><meta name="description" content="{html.escape(p['desc'],quote=True)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#E8EDE6"><meta name="business-profile-verification" content="NZvYCQcu-hClcEaEQtw5CIdkDBLHupT7clWY6rMcM74"><link rel="icon" href="/assets/ascovita_logo_192.png"><meta property="og:type" content="website"><meta property="og:site_name" content="Ascovita Healthcare"><meta property="og:title" content="{html.escape(p['title'],quote=True)}"><meta property="og:description" content="{html.escape(p['desc'],quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://www.ascovita.com/assets/og-ascovita.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Ascovita Healthcare nutraceutical manufacturing in Anand, Gujarat"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(p['title'],quote=True)}"><meta name="twitter:description" content="{html.escape(p['desc'],quote=True)}"><meta name="twitter:image" content="https://www.ascovita.com/assets/og-ascovita.jpg"><meta name="author" content="Ascovita Healthcare">{'' if route=='/404' else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'}<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary"><link rel="preload" href="/assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css?v=seo-refresh-1"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script><script async src="https://www.googletagmanager.com/gtag/js?id=G-47ESBFEQ76"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-47ESBFEQ76');</script>'''
 if route=='/':head+='<link rel="preload" as="image" href="/assets/hero-manufacturing.webp" imagesrcset="/assets/hero-manufacturing-800.webp 800w, /assets/hero-manufacturing.webp 1400w" imagesizes="(max-width:680px) 100vw, (max-width:1180px) 60vw, 700px" fetchpriority="high">'
 if route=='/404':head+='<meta name="robots" content="noindex">'
 document=head+'</head><body><a class="skip" href="#app">Skip to content</a>'+nav+'<main id="app" tabindex="-1" data-page="'+route+'">'+urls(body)+'</main>'+footer+'<script src="/assets/site.js?v=seo-refresh-1" defer></script></body></html>'
 document=document.replace('data-nav="'+route+'"','data-nav="'+route+'" aria-current="page"')
 path=root/('index.html' if route=='/' else '404.html' if route=='/404' else route.strip('/')+'/index.html');path.parent.mkdir(parents=True,exist_ok=True);path.write_text(document)
 if route not in ['/','/404']:
  (root/(route.strip('/')+'.html')).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ascovita Healthcare</title><link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0;url={url}"></head><body><a href="{url}">Continue to Ascovita Healthcare</a></body></html>')
valid=[r for r in pages if r!='/404']
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://www.ascovita.com'+(r+'/' if r!='/' else '/')+'</loc><lastmod>'+BUILD_DATE+'</lastmod></url>' for r in valid)+'</urlset>')
ai_bots=['GPTBot','OAI-SearchBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','PerplexityBot','Google-Extended','Applebot-Extended','Bingbot']
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /source/\nDisallow: /scripts/\n\n# Search and AI answer engines are welcome to read and cite this site.\n'+''.join(f'User-agent: {b}\nAllow: /\nDisallow: /source/\nDisallow: /scripts/\n\n' for b in ai_bots)+'Sitemap: https://www.ascovita.com/sitemap.xml\n')
llms=['# Ascovita Healthcare','','> Nutraceutical and effervescent tablet manufacturer in Anand, Gujarat, India. Private label, white label and contract manufacturing, formulation, packaging, brand launch and export supply.','',
 '## Key facts','',
 '- Company: Ascovita Healthcare, near Rajshivalay Cinema, Anand, Gujarat 388001, India',
 '- Formats: effervescent tablets (speciality), tablets, capsules, softgels, powders, sachets',
 '- Services: private label, white label, contract manufacturing, product development and formulation, packaging and labelling, brand launch, distribution and wholesale, franchise, export',
 '- Minimum order: from 500 units per SKU on selected products, confirmed in each quotation',
 '- Quotation: aimed within 48 hours of a clear brief',
 '- Credentials stated by the company: FSSAI licensed, WHO-GMP compliant operations, MSME registered; request current documents for procurement',
 '- Founder: Amit Dantani (R&D, production and quality) · WhatsApp +91 98985 82650 · ascovitahealthcare@gmail.com',
 '- Co-Founder & CEO: Aamin Ghachivahora (brand launch, websites, e-commerce, marketing) · WhatsApp +91 72658 84137 · ascovitaa@gmail.com',
 '- Hours: Monday to Saturday, 9:30 AM to 6:30 PM IST; English, Hindi, Gujarati',
 '- Own consumer brand: Ozylix (https://www.ozylix.com/). Demo storefront: Ascofizz (https://www.ascofizz.com/)',
 '- Product range: '+', '.join(pr['name'] for pr in products),'',
 '## Pages','']
for r in valid:
 u='https://www.ascovita.com'+(r+'/' if r!='/' else '/');llms.append(f'- [{pages[r]["title"]}]({u}): {pages[r]["desc"]}')
(root/'llms.txt').write_text('\n'.join(llms)+'\n')
(root/'.nojekyll').touch()
print('Built',len(pages),'pages')
