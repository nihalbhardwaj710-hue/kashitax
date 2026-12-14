#!/usr/bin/env python3
"""Builds the Kashi Universe website into ../../kashitax/website (static files, no server)."""
import os, json, html, shutil
from data import *
from catalog import CATALOG, STEPS, NOTE
from icons import svc_icon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'website')
SITE = 'https://kashitax.pages.dev'
E = html.escape

def t(pair, tag='span'):
    en, hi = pair
    return f'<{tag} class="en">{en}</{tag}><{tag} class="hi">{hi}</{tag}>'
def tt(pair):  # inline text for both, no wrapper tags needed for attributes handled by JS
    return t(pair)

ICON = {
 'receipt':'<path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3Z"/><path d="M9 8h6M9 12h6"/>',
 'calc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01"/>',
 'brief':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 'id':'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c.8-1.4 1.8-2 3-2s2.2.6 3 2M14 10h4M14 13h3"/>',
 'cap':'<path d="m2 9 10-5 10 5-10 5L2 9Z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'chat':'<path d="M21 12a8 8 0 0 1-11.8 7L4 20l1.1-4.6A8 8 0 1 1 21 12Z"/>',
 'file':'<path d="M14 3H6v18h12V7l-4-4Z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 'shield':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
 'truck':'<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 'book':'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Z"/><path d="M4 19a2 2 0 0 1 2-2h13"/>',
 'badge':'<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
 'chart':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'bank':'<path d="m3 9 9-5 9 5M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3Z"/>',
 'car':'<path d="M5 16V11l2-5h10l2 5v5"/><path d="M3 16h18v3H3z"/><circle cx="7.5" cy="13" r="1"/><circle cx="16.5" cy="13" r="1"/>',
 'heart':'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
 'star':'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9L12 3Z"/>',
 'check':'<path d="m5 12 5 5 9-10"/>',
 'down':'<path d="m6 9 6 6 6-6"/>',
 'right':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
 'x':'<path d="M6 6l12 12M18 6 6 18"/>',
 'plus':'<path d="M12 5v14M5 12h14"/>',
}
def ic(name, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'
WA_ICON = '<svg class="i" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.2.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg>'

def val(v):  # rate value may be str or (en,hi)
    return t(v) if isinstance(v, tuple) else E(v)

def price_label(s):
    if not s.get('price'): return t(('Ask us','बात करें'))
    p = s['price']
    if s.get('price_from'): return t((f'From {p}', f'{p} से'))
    return p

def head(title, desc, path, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>try{{var l=new URLSearchParams(location.search).get('lang')||localStorage.getItem('kt_lang');if(l==='hi'||l==='en')document.documentElement.lang=l}}catch(e){{}}</script>
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0A1A44">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/img/icon.png">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Kashi Universe">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/img/preview.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v=15">
{extra}
</head>
<body>
<a class="skip" href="#main">{t(("Skip to content","मुख्य सामग्री पर जाएँ"))}</a>
'''

SHORT={'gst':('GST','GST'),'itax':('Income Tax','आयकर'),'loan':('Loans','लोन'),'docs':('Documents','दस्तावेज़'),'forms':('Forms','फ़ॉर्म'),'other':('More','अन्य')}
def header():
    menus = ''
    drawer = ''
    for cid, cname, _ in CATS:
        items = [s for s in S if s['cat'] == cid]
        links = ''.join(f'<a href="/services/{s["slug"]}"><span>{t(s["name"])}</span><span>{price_label(s)}</span></a>' for s in items)
        if cid == 'forms': links += f'<a href="/jobs"><span>{t(("All open government forms","सभी खुले सरकारी फ़ॉर्म"))}</span><span>{ic("right")}</span></a>'
        menus += f'<div class="dd"><button type="button" aria-expanded="false">{t(SHORT[cid])}{ic("down")}</button><div class="menu">{links}</div></div>'
        drawer += f'<details><summary>{t(cname)}{ic("down")}</summary>{links}</details>'
    strip_items = ['gst-registration','gst-return','itr-filing','udyam-registration','project-report','pan-card','passport','govt-job-form','scholarship','tds-return']
    strip = ''.join(f'<a href="/services/{k}">{ic("check")}{t(BY[k]["name"])}</a>' for k in strip_items)
    return f'''<div class="topbar"><div class="wrap"><b>{t(("LIVE","लाइव"))}</b><span class="tl-long">{t(("Government forms open now:","अभी खुले सरकारी फ़ॉर्म:"))} <span class="num" data-open-count>40+</span></span><span class="tl-short"><span class="num" data-open-count>40+</span> {t(("forms open","फ़ॉर्म खुले"))}</span><a href="/jobs">{t(("See the list","सूची देखें"))}</a></div></div>
<header class="hd"><div class="wrap row">
  <a class="logo" href="/" aria-label="Kashi Universe home"><img src="/img/icon.png" alt="" width="40" height="40"><span><b>Kashi Universe</b><small>{t(("Tax, business and form services","टैक्स, बिज़नेस और फ़ॉर्म सेवाएँ"))}</small></span></a>
  <nav class="nav" aria-label="Services">{menus}<a href="/all-services">{t(("All services","सभी सेवाएँ"))}</a></nav>
  <div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="hi" aria-pressed="false">हिंदी</button></div>
  <a class="btn b-yellow sm talk" href="#" data-wa-generic>{t(("Talk to an expert","विशेषज्ञ से बात करें"))}</a>
  <button class="burger" type="button" aria-label="Menu" aria-expanded="false" data-open-drawer><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">{ICON["menu"]}</svg></button>
</div></header>
<div class="strip"><div class="wrap">{strip}</div></div>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="top"><b>Kashi Universe</b><button class="close" type="button" aria-label="Close" data-close-drawer>{ic("x")}</button></div>
  {drawer}
  <a class="plain" href="/all-services">{t(("All services (A to Z)","सभी सेवाएँ (पूरी सूची)"))}</a>
  <a class="plain" href="/jobs">{t(("Government jobs and scholarships","सरकारी नौकरी और छात्रवृत्ति"))}</a>
  <a class="plain" href="/#team">{t(("Our team","हमारी टीम"))}</a>
  <a class="plain" href="/#contact">{t(("Contact","संपर्क"))}</a>
  <div class="acts"><a class="btn b-green full" href="#" data-wa-generic>{WA_ICON}{t(("Chat on WhatsApp","WhatsApp पर बात करें"))}</a><a class="btn b-line full" href="tel:+{PHONE}">{ic("phone")}{t(("Call","कॉल करें"))} {PHONE_SHOW}</a></div>
</div>
'''

def footer():
    col = lambda cid: ''.join(f'<a href="/services/{s["slug"]}">{t(s["name"])}</a>' for s in S if s['cat']==cid)
    return f'''<footer><div class="wrap">
  <div class="cols">
    <div><div class="brand"><img src="/img/icon.png" alt="" width="38" height="38"><b>Kashi Universe</b></div>
      <p>{t(("Tax, business and government form services for Ghazipur, Uttar Pradesh. Visit our office, or get your work done on WhatsApp.","ग़ाज़ीपुर, उत्तर प्रदेश के लिए टैक्स, बिज़नेस और सरकारी फ़ॉर्म सेवाएँ। ऑफ़िस आइए, या WhatsApp पर काम करवाइए।"))}</p>
      <p style="margin-top:12px"><a href="tel:+{PHONE}">{PHONE_SHOW}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <details class="fcol"><summary>{t(("GST and Income Tax","GST और आयकर"))}{ic("down")}</summary><div class="fl">{col("gst")}{col("itax")}</div></details>
    <details class="fcol"><summary>{t(("Business and Documents","बिज़नेस और दस्तावेज़"))}{ic("down")}</summary><div class="fl">{col("loan")}{col("docs")}</div></details>
    <details class="fcol"><summary>{t(("Students and More","छात्र और अन्य"))}{ic("down")}</summary><div class="fl"><a href="/all-services">{t(("All services (A to Z)","सभी सेवाएँ (पूरी सूची)"))}</a>{col("forms")}<a href="/jobs">{t(("Open government forms","खुले सरकारी फ़ॉर्म"))}</a>{col("other")}</div></details>
  </div>
  <div class="bot"><span>© <span data-year>2026</span> Kashi Universe (Kashi Tax &amp; Business Services), {t(("Near Harishchandra PG College, Kashi Library, Ghazipur, Uttar Pradesh","हरिश्चंद्र पीजी कॉलेज के पास, काशी लाइब्रेरी, ग़ाज़ीपुर, उत्तर प्रदेश"))}</span>
  <span class="legal-links"><a href="/contact-us">{t(("Contact us","संपर्क करें"))}</a><a href="/terms">{t(("Terms","नियम और शर्तें"))}</a><a href="/privacy-policy">{t(("Privacy","गोपनीयता नीति"))}</a><a href="/refund-policy">{t(("Refund and cancellation","रिफ़ंड और रद्द करना"))}</a><a href="/delete-account">{t(("Delete account","खाता हटाएँ"))}</a></span>
  <span>{t(("We are not a government office. We fill forms on the official government websites.","हम सरकारी दफ़्तर नहीं हैं। हम आधिकारिक सरकारी वेबसाइटों पर फ़ॉर्म भरते हैं।"))}</span></div>
</div></footer>
<a class="wa-float" href="#" data-wa-generic aria-label="WhatsApp">{WA_ICON.replace('class="i"','')}</a>
<dialog id="pm"><div class="pm" style="position:relative"><button class="x" type="button" aria-label="Close" data-close-pm>{ic("x")}</button><div data-pm-body></div></div></dialog>
<script>window.KU={json.dumps({"phone":PHONE,"services":{s["slug"]:[s["name"][0],s["name"][1]] for s in S}}, ensure_ascii=False)};</script>
<script src="/site.js?v=12" defer></script>
</body></html>'''

def svc_card(s):
    return f'''<a class="sv" href="/services/{s["slug"]}"><span class="tt">{svc_icon(s["slug"], s["cat"])}<h3>{t(s["name"])}</h3></span><p>{t(s["short"])}</p>
<span class="ft"><b>{price_label(s)}</b><span>{t(("Details","विवरण"))}{ic("right")}</span></span></a>'''

def options():
    o = f'<option value="">{""}</option>'
    o = ''
    for cid, cname, _ in CATS:
        o += f'<optgroup label="{E(cname[0])} / {E(cname[1])}">' + ''.join(f'<option value="{s["slug"]}">{E(s["name"][0])} / {E(s["name"][1])}</option>' for s in S if s['cat']==cid) + '</optgroup>'
    return o

def lead_form(slug=None, compact=False):
    sel = '' if slug else f'''<div class="field wide"><label for="f-s">{t(("Service","सेवा"))}</label><select id="f-s" name="service"><option value="">Choose a service / सेवा चुनें</option>{options()}</select></div>'''
    hidden = f'<input type="hidden" name="service" value="{slug}">' if slug else ''
    import re as _re
    k = _re.sub(r'\W', '', (slug or '').replace('@','rq'))[:12]
    return f'''<form data-lead novalidate>{hidden}
  <div class="field"><label for="f-n{k}">{t(("Your name","आपका नाम"))}</label><input id="f-n{k}" name="name" autocomplete="name" required><span class="msg">{t(("Please write your name","कृपया नाम लिखें"))}</span></div>
  <div class="field"><label for="f-m{k}">{t(("Mobile number","मोबाइल नंबर"))}</label><input id="f-m{k}" name="mobile" inputmode="numeric" autocomplete="tel" maxlength="13" required><span class="msg">{t(("Enter a 10-digit mobile number","10 अंकों का मोबाइल नंबर लिखें"))}</span></div>
  {sel}
  <button class="btn b-yellow full {'wide' if not slug else ''}" type="submit"><span class="lbl">{t(("Send request","अनुरोध भेजें"))}</span></button>
  <div class="done {'wide' if not slug else ''}" hidden role="status"></div>
  <p class="tiny {'wide' if not slug else ''}">{t(("We call you back within 2 hours (9 AM to 9 PM). Or","हम 2 घंटे में कॉल करते हैं (सुबह 9 से रात 9)। या"))} <a href="#" data-wa-generic>{t(("chat on WhatsApp","WhatsApp पर बात करें"))}</a>.</p>
</form>'''

def crew():
    out=''
    lines={'nihal':(("Founder. I talk to every customer myself.","संस्थापक। हर ग्राहक से मैं ख़ुद बात करता हूँ।")),
           'rudra':(("Tax Expert, CA Final. GST, ITR, TDS.","टैक्स विशेषज्ञ, CA फ़ाइनल। GST, ITR, TDS।")),
           'kritman':(("Online forms: jobs, exams, admissions.","ऑनलाइन फ़ॉर्म: नौकरी, परीक्षा, एडमिशन।"))}
    for p in TEAM:
        if p['id'] not in lines: continue
        first=' first' if p['id']=='nihal' else ''
        out+=f'<button type="button" class="cm{first}" data-person="{p["id"]}"><img src="/img/{p["img"]}" alt="" width="64" height="64"><span><b>{E(p["name"][0])}</b><span>{t(lines[p["id"]])}</span></span>{ic("right")}</button>'
    return out

def full_catalog():
    cats=list(CATALOG)
    extra=[('docs',('Government Documents','सरकारी दस्तावेज़'),('PAN, passport, licence, voter ID, ration card and more.','पैन, पासपोर्ट, लाइसेंस, वोटर आईडी, राशन कार्ड और बहुत कुछ।')),
           ('forms',('Students and Online Forms','छात्र और ऑनलाइन फ़ॉर्म'),('Job, admission, exam and scholarship forms.','नौकरी, एडमिशन, परीक्षा और छात्रवृत्ति फ़ॉर्म।'))]
    for key,name,intro in extra:
        items=[(s['name'][0],s['name'][1],s['slug']) for s in S if s['cat']==key]
        cats.insert(len(cats)-1, dict(key=key,name=name,intro=intro,docs=[d for s in S if s['cat']==key for d in s['docs']][:4],items=items,price=(('Service charge ₹199 + government fee','सर्विस चार्ज ₹199 + सरकारी फ़ीस') if key=='docs' else ('Service charge from ₹199','सर्विस चार्ज ₹199 से'))))
    return cats

def total_count():
    return sum(len(c['items']) for c in full_catalog())

def catalog_page():
    cats=full_catalog()
    chips=''.join(f'<a href="#c-{c["key"]}">{t(c["name"])} <span>{len(c["items"])}</span></a>' for c in cats)
    steps=''.join(f'<li><b>{t(a)}</b> {t(b)}</li>' for a,b in STEPS)
    secs=''
    for c in cats:
        docs=''.join(f'<li>{ic("check")}{t(d)}</li>' for d in c['docs'])
        rows=''
        for en,hi,link in c['items']:
            det=f'<a class="btn b-line sm" href="/services/{link}">{t(("Full details","पूरी जानकारी"))}{ic("right")}</a>' if link else ''
            rows+=f"""<div class="job ci" data-name="{E(en.lower())} {E(hi)}"><button aria-expanded="false"><div><div class="t">{t((E(en),E(hi)))}</div></div><span class="r">{'<span class="tag green">'+t(("Details page","विवरण पेज"))+'</span>' if link else ''}<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></span></button>
<div class="body"><div class="cbody"><div><h3>{t(("Documents usually needed","आम तौर पर ज़रूरी दस्तावेज़"))}</h3><ul class="cdocs">{docs}</ul></div><div><h3>{t(("How it works","काम कैसे होता है"))}</h3><ol class="csteps">{steps}</ol></div></div>
<div class="cacts"><button class="btn b-yellow sm" type="button" data-req="{E(en)}" data-req-hi="{E(hi)}">{t(("Request this service","यह सेवा चाहिए"))}</button>{det}</div></div></div>"""
        pr=f'<span class="cprice">{t(c["price"])}</span>' if c.get('price') else ''
        secs+=f'<section class="cat" id="c-{c["key"]}"><div class="chead"><h2>{t(c["name"])}</h2><p>{t(c["intro"])}</p>{pr}</div><div class="jobs">{rows}</div></section>'
    body=f"""{header()}
<main id="main">
<section class="sp-hero" style="padding-bottom:24px"><div class="wrap"><div class="crumb"><a href="/">{t(("Home","होम"))}</a> / {t(("All services","सभी सेवाएँ"))}</div>
<h1 style="font-size:38px">{t((f"All services ({total_count()})",f"सभी सेवाएँ ({total_count()})"))}</h1>
<p class="lead" style="color:var(--muted);margin-top:10px;max-width:720px">{t(("GST, income tax, company and ROC work, accounts, audits, loans, licences and every online government service. Tap a service, then tap Request. Our team will call you with the exact price.","GST, आयकर, कंपनी और ROC, हिसाब-किताब, ऑडिट, लोन, लाइसेंस और हर ऑनलाइन सरकारी सेवा। सेवा पर टैप करें, फिर \"यह सेवा चाहिए\" दबाएँ। हमारी टीम सही रेट के साथ कॉल करेगी।"))}</p>
<div class="toolbar" style="margin-top:22px"><input class="search" id="catSearch" type="search" data-ph-en="Search a service, e.g. PF claim, LLP, AOC-4, khatauni" data-ph-hi="सेवा खोजें, जैसे PF क्लेम, LLP, AOC-4, खतौनी" aria-label="Search"><span class="count" id="catCount"></span></div>
<nav class="chips" aria-label="Categories">{chips}</nav></div></section>
<div class="wrap catwrap">{secs}<p class="callout" style="margin:10px 0 60px">{t(NOTE)}</p></div>
</main>
<dialog id="rq"><div class="pm" style="position:relative"><button class="x" type="button" aria-label="Close" data-close-rq>{ic("x")}</button>
<h3 style="padding-right:40px" data-rq-title></h3><p style="font-size:13.5px;color:var(--muted);margin:4px 0 14px">{t(("Leave your name and number. Our team will call you with the price and documents.","नाम और नंबर दें। हमारी टीम रेट और दस्तावेज़ के साथ कॉल करेगी।"))}</p>
{lead_form("@")}</div></dialog>
{footer()}"""
    write('all-services.html', head('All Services: GST, Income Tax, ROC, Audit, Loans, PF and Online Forms | Kashi Universe, Ghazipur',
        'Every tax, accounting, company, licence and online government service we offer in Ghazipur, Uttar Pradesh. Request any service and our team calls you.', '/all-services') + body)

def write(path, s):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

# ---------------- HOME ----------------
def home():
    tabs = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i==0 else "false"}" aria-controls="p-{cid}" id="t-{cid}">{t(cn)}</button>' for i,(cid,cn,_) in enumerate(CATS))
    panels = ''.join(f'<div class="panel grid-s" role="tabpanel" id="p-{cid}" aria-labelledby="t-{cid}" {"" if i==0 else "hidden"}>' + ''.join(svc_card(s) for s in S if s['cat']==cid) + '</div>' for i,(cid,cn,_) in enumerate(CATS))
    team = ''.join(f'''<button class="person" type="button" data-person="{p["id"]}"><img src="/img/{p["img"]}" alt="" width="96" height="96" loading="lazy"><b>{E(p["name"][0])}</b><span>{t(p["role"])}</span><em>{t(("View profile","प्रोफ़ाइल देखें"))}</em></button>''' for p in TEAM)
    faq = ''.join(f'<details><summary>{t(q)}{ic("plus")}</summary><p>{t(a)}</p></details>' for q,a in HOME_FAQ)
    people = {p['id']: {'img':p['img'],'name':p['name'][0],'role':p['role'],'work':p['work'],'edu':p['edu'],'exp':p['exp'],'contact':p.get('contact',False)} for p in TEAM}
    body = f'''{header()}
<main id="main">
<section class="hero2" aria-labelledby="h2Title"><div class="wrap h2grid">
  <div class="h2copy">
    <span class="h2chip" data-enter="1"><i>{t(("NEW","नया"))}</i>{t(("Kashi Tax is now Kashi Universe","Kashi Tax अब Kashi Universe है"))}</span>
    <h1 id="h2Title" data-enter="1">{t(("Tax, loan papers and government forms, <em>done by experts</em> in Ghazipur","टैक्स, लोन के कागज़ और सरकारी फ़ॉर्म, <em>एक्सपर्ट के हाथों</em>, ग़ाज़ीपुर में"))}</h1>
    <p class="h2lead" data-enter="2">{t(("GST, income tax return, PAN, Udyam, job and scholarship forms. Send documents from home, track the work, and for most work pay after it is done.","GST, आयकर रिटर्न, PAN, उद्यम, नौकरी और स्कॉलरशिप फ़ॉर्म। घर से दस्तावेज़ भेजें, काम देखते रहें, और ज़्यादातर काम का भुगतान काम के बाद।"))}</p>
    <form class="h2search" action="/all-services" method="get" role="search" data-enter="2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><label class="sr" for="heroQ">{t(("Search a service","सेवा खोजें"))}</label><input id="heroQ" name="q" type="search" autocomplete="off" data-ph-en="Search GST return, ITR, PAN card…" data-ph-hi="GST रिटर्न, ITR, PAN कार्ड खोजें…" placeholder="Search GST return, ITR, PAN card…"><button type="submit">{t(("Search","खोजें"))}</button></form>
    <div class="h2acts" data-enter="3"><a class="btn b-yellow" href="#quick">{t(("Request a call back","कॉल बैक माँगें"))}</a><a class="btn h2ghost" href="https://nihalbhardwaj710-hue.github.io/kashitax/" target="_blank" rel="noopener">{t(("Download the app","ऐप डाउनलोड करें"))}</a></div>
    <ul class="h2facts" data-enter="3"><li><b>{t(("Pay after work","काम के बाद भुगतान"))}</b></li><li><b class="num" data-open-count>40+</b> {t(("forms open now","फ़ॉर्म अभी खुले"))}</li><li><b>9 AM – 9 PM</b> {t(("every day","रोज़"))}</li></ul>
  </div>
  <div class="h2visual" data-enter="4" aria-hidden="true">
    <div class="h2phone"><img src="/img/app-home.jpg" alt="" width="540" height="960" fetchpriority="high"></div>
    <div class="h2stack">
      <div class="h2card">{svc_icon("gst-return",variant="F")}<span><small>GST</small><b>{t(("GSTR-3B filed on time","GSTR-3B समय पर फ़ाइल"))}</b></span><em>{t(("Done","हो गया"))}</em></div>
      <div class="h2card">{svc_icon("itr-filing",variant="F")}<span><small>{t(("INCOME TAX","आयकर"))}</small><b>{t(("ITR filed and verified","ITR फ़ाइल और वेरिफ़ाई"))}</b></span><em>{t(("Done","हो गया"))}</em></div>
      <div class="h2card">{svc_icon("pan-card",variant="F")}<span><small>{t(("DOCUMENTS","दस्तावेज़"))}</small><b>{t(("PAN application sent","PAN आवेदन भेजा"))}</b></span><em>{t(("Done","हो गया"))}</em></div>
      <div class="h2card">{svc_icon("govt-job-form",variant="F")}<span><small>{t(("FORMS","फ़ॉर्म"))}</small><b>{t(("UP Police form submitted","UP पुलिस फ़ॉर्म जमा"))}</b></span><em>{t(("Done","हो गया"))}</em></div>
    </div>
  </div>
</div>
</section>
<nav class="paths" aria-label="{E("Choose a section")}"><div class="wrap">
  <div class="path biz"><a class="pm-main" href="/all-services"><span class="pi" aria-hidden="true">₹</span><span><b>{t(("Tax and Business","टैक्स और बिज़नेस"))}</b><small>{t(("GST, income tax, loans, documents","GST, आयकर, लोन, दस्तावेज़"))}</small></span></a></div>
  <div class="path stu"><a class="pm-main" href="/students"><span class="pi" aria-hidden="true">🎓</span><span><b>{t(("Students","छात्र"))} <i class="newchip">{t(("NEW","नया"))}</i></b><small>{t(("Scholarship money check, HDFC","स्कॉलरशिप पैसा चेक, HDFC"))}</small></span></a>
    <a class="pig" href="{IG_STU}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>@studentupdate.in</a></div>
</div></nav>
<section class="hero"><div class="wrap grid">
  <div>
    <div class="quick" id="quick" data-enter="3"><h2>{t(("Tell us what you need. We will call you back.","बताइए क्या काम है। हम आपको कॉल करेंगे।"))}</h2>{lead_form()}</div>
  </div>
  <aside class="crew" data-enter="4" aria-labelledby="crewH">
    <h2 id="crewH">{t(("The people who do your work","आपका काम करने वाले लोग"))}</h2>
    {crew()}
    <div class="safe"><span class="flip" aria-hidden="true"><span class="fc front"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><rect x="9" y="11" width="6" height="5" rx="1"/><path d="M10 11V9.5a2 2 0 0 1 4 0V11"/></svg></span><span class="fc back"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg></span></span>
      <div><span class="brandline">Kashi Universe</span><b class="shine">{t(("DOCUMENT PROTECT","डॉक्यूमेंट सुरक्षा"))}</b><span class="rot"><span>{t(("Used only for your work","सिर्फ़ आपके काम के लिए"))}</span><span>{t(("We never ask for passwords","हम कभी पासवर्ड नहीं माँगते"))}</span><span>{t(("Got a notice? We reply for you","नोटिस आया? जवाब हम देंगे"))}</span></span></div></div>
  </aside>
</div></section>

<div class="facts"><div class="wrap">
  <div><b>{t(("Pay after work","काम के बाद भुगतान"))}</b><span>{t(("On most services","ज़्यादातर सेवाओं पर"))}</span></div>
  <div><b class="num" data-open-count>40+</b><span>{t(("Government forms open now","अभी खुले सरकारी फ़ॉर्म"))}</span></div>
  <div><b>{t(("9 AM – 9 PM","सुबह 9 – रात 9"))}</b><span>{t(("Open every day","रोज़ खुला"))}</span></div>
  <div><b>{t(("English and हिंदी","English और हिंदी"))}</b><span>{t(("Talk in your language","अपनी भाषा में बात करें"))}</span></div>
</div></div>

<section class="s" id="services"><div class="wrap">
  <div class="head"><h2>{t(("Our services","हमारी सेवाएँ"))}</h2><p>{t(("Pick a service to see the price, the steps and the documents you need.","सेवा चुनें और देखें: रेट, काम के स्टेप और ज़रूरी दस्तावेज़।"))}</p></div>
  <div class="tabs" role="tablist">{tabs}</div>
  {panels}
  <div class="allsvc"><div><b>{t((f"{total_count()}+ services in one place","{total_count()}+ सेवाएँ एक जगह"))}</b><span>{t(("Company registration, ROC, audit, PF claim, e-District certificates, tickets and much more.","कंपनी रजिस्ट्रेशन, ROC, ऑडिट, PF क्लेम, ई-डिस्ट्रिक्ट प्रमाण पत्र, टिकट और बहुत कुछ।"))}</span></div><a class="btn b-blue" href="/all-services">{t(("See all services","सभी सेवाएँ देखें"))}{ic("right")}</a></div>
</div></section>

<section class="s alt" id="forms"><div class="wrap">
  <div class="head row"><div><h2>{t(("Government forms closing soon","जल्द बंद होने वाले सरकारी फ़ॉर्म"))}</h2><p>{t(("Updated every day at 8 AM and 5 PM. We fill any of these from ₹199.","रोज़ सुबह 8 और शाम 5 बजे अपडेट। इनमें से कोई भी फ़ॉर्म हम ₹199 से भरते हैं।"))}</p></div>
  <a class="btn b-line" href="/jobs">{t(("See all forms","सभी फ़ॉर्म देखें"))}{ic("right")}</a></div>
  <div class="jobs" id="jobList" data-limit="6"><div class="empty">{t(("Loading…","लोड हो रहा है…"))}</div></div>
</div></section>

<section class="s"><div class="wrap">
  <div class="head"><h2>{t(("How it works","काम कैसे होता है"))}</h2><p>{t(("No need to visit. Everything can be done on WhatsApp.","ऑफ़िस आने की ज़रूरत नहीं। सब काम WhatsApp पर हो सकता है।"))}</p></div>
  <div class="steps">
    <div class="step"><h3>{t(("Tell us on WhatsApp","WhatsApp पर बताएँ"))}</h3><p>{t(("Say what you need and send photos of your documents.","बताएँ क्या काम है और दस्तावेज़ों की फ़ोटो भेजें।"))}</p></div>
    <div class="step"><h3>{t(("We do the work","हम काम करते हैं"))}</h3><p>{t(("Our team fills the form or does the filing, and calls you if anything is unclear.","हमारी टीम फ़ॉर्म भरती है या फ़ाइलिंग करती है, और कोई सवाल हो तो कॉल करती है।"))}</p></div>
    <div class="step"><h3>{t(("Get the PDF, then pay","PDF पाएँ, फिर भुगतान"))}</h3><p>{t(("You get the finished PDF on WhatsApp. Pay by UPI or cash.","तैयार PDF WhatsApp पर मिलती है। UPI या नकद से भुगतान करें।"))}</p></div>
  </div>
</div></section>


<section class="s" style="padding-top:56px;padding-bottom:56px"><div class="wrap"><div class="appband">
  <div><h2>{t(("Get the Kashi Universe app","Kashi Universe ऐप डाउनलोड करें"))}</h2><p>{t(("Send requests, upload documents, chat with our team and track your work. Free Android app.","अनुरोध भेजें, दस्तावेज़ अपलोड करें, टीम से चैट करें और काम का स्टेटस देखें। मुफ़्त Android ऐप।"))}</p></div>
  <a class="btn b-yellow" href="https://nihalbhardwaj710-hue.github.io/kashitax/?app=1">{t(("Download the app","ऐप डाउनलोड करें"))}</a>
</div></div></section>

<section class="s alt"><div class="wrap">
  <div class="head"><h2>{t(("Common questions","अक्सर पूछे जाने वाले सवाल"))}</h2></div>
  <div class="faq">{faq}</div>
</div></section>

<section class="s" id="contact"><div class="wrap">
  <div class="head"><h2>{t(("Visit our office","हमारे ऑफ़िस आइए"))}</h2><p>{t(("Near Harishchandra PG College, Kashi Library, Ghazipur, Uttar Pradesh.","हरिश्चंद्र पीजी कॉलेज के पास, काशी लाइब्रेरी, ग़ाज़ीपुर, उत्तर प्रदेश।"))}</p></div>
  <div class="contact">
    <div class="info">
      <a class="it" href="tel:+{PHONE}">{ic("phone")}<div><b>{t(("Call us","कॉल करें"))}</b><span>{PHONE_SHOW}</span></div></a>
      <a class="it" href="#" data-wa-generic>{ic("chat")}<div><b>WhatsApp</b><span>{t(("Send documents and get work done from home","दस्तावेज़ भेजें, काम घर बैठे करवाएँ"))}</span></div></a>
      <div class="it">{ic("clock")}<div><b>{t(("Open daily, 9 AM to 9 PM","रोज़ सुबह 9 से रात 9 बजे तक"))}</b><span>{t(("Work sent at night starts the next morning","रात में भेजा गया काम अगली सुबह शुरू होता है"))}</span></div></div>
      <a class="it" href="mailto:{EMAIL}">{ic("mail")}<div><b>{t(("Email","ईमेल"))}</b><span>{EMAIL}</span></div></a>
    </div>
    <div class="map"><iframe title="Map: Kashi Universe office, Ghazipur" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Harishchandra+PG+College+Jakhania+Ghazipur&output=embed"></iframe></div>
  </div>
</div></section>
<section class="s alt" id="team"><div class="wrap">
  <div class="head"><h2>{t(("Meet our team","हमारी टीम से मिलिए"))}</h2><p>{t(("Local people from Ghazipur who handle your work with care. Tap a name to see the full profile.","ग़ाज़ीपुर के अपने लोग, जो आपका काम ध्यान से करते हैं। पूरी प्रोफ़ाइल देखने के लिए नाम पर टैप करें।"))}</p></div>
  <div class="team">{team}</div>
</div></section>
</main>
<script>window.KU_TEAM={json.dumps(people, ensure_ascii=False)};</script>
{footer()}'''
    ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"AccountingService","name":"Kashi Universe (Kashi Tax & Business Services)","telephone":"+"+PHONE,"email":EMAIL,"url":SITE,
        "address":{"@type":"PostalAddress","streetAddress":"Near Harishchandra PG College, Kashi Library","addressLocality":"Ghazipur","addressRegion":"Uttar Pradesh","addressCountry":"IN"},"openingHours":"Mo-Su 09:00-21:00","priceRange":"₹51 - ₹3000"}) + '</script>'
    write('index.html', head('Kashi Universe | Tax, GST, ITR, Loans and Government Forms in Ghazipur, Uttar Pradesh',
        'GST registration and returns, income tax returns, Udyam, loan project reports, PAN, passport, government job and scholarship forms in Ghazipur, Uttar Pradesh. Call or WhatsApp 83170 04490.', '/', ld) + body)

# ---------------- SERVICE PAGES ----------------
def service(s):
    cat = dict((c[0], c[1]) for c in CATS)[s['cat']]
    steps = ''.join(f'<li><i>{i+1}</i><b>{t(a)}</b><span>{t(b)}</span></li>' for i,(a,b) in enumerate(s['steps']))
    docs = ''.join(f'<li>{ic("check")}<span>{t(d)}</span></li>' for d in s['docs'])
    rates = ''.join(f'<tr><td>{t(n)}</td><td>{val(v)}</td></tr>' for n,v in s['rates'])
    faq = ''.join(f'<details><summary>{t(q)}{ic("plus")}</summary><p>{t(a)}</p></details>' for q,a in s['faq'])
    related = [x for x in S if x['cat']==s['cat'] and x['slug']!=s['slug']][:3]
    if len(related) < 3: related += [x for x in S if x['slug'] in ('gst-registration','itr-filing','govt-job-form') and x['slug']!=s['slug'] and x not in related][:3-len(related)]
    govt = s.get('govt')
    unit = f' <span>{t(s["price_unit"])}</span>' if s.get('price_unit') else ''
    note_pay = t(("Government fee, if any, is extra. Our charge is paid after the work.","सरकारी फ़ीस (अगर हो) अलग है। हमारा चार्ज काम के बाद।")) if govt else t(("Our charge is paid after the work.","हमारा चार्ज काम होने के बाद।"))
    extra_link = ''
    if s.get('jobs'): extra_link = f'<a class="btn b-blue full" style="margin-top:10px" href="/jobs">{t(("See all open job forms","सभी खुले नौकरी फ़ॉर्म देखें"))}</a>'
    if s.get('sch'): extra_link = f'<a class="btn b-blue full" style="margin-top:10px" href="/jobs#scholarship">{t(("See open scholarships","खुली छात्रवृत्तियाँ देखें"))}</a>'
    body = f'''{header()}
<main id="main">
<section class="sp-hero"><div class="wrap sp">
  <div>
    <div class="crumb"><a href="/">{t(("Home","होम"))}</a> / <a href="/#services">{t(cat)}</a> / {t(s["name"])}</div>
    <div class="sph">{svc_icon(s["slug"], s["cat"])}<h1>{t(s["name"])}</h1></div>
    <p class="lead">{t(s["lead"])}</p>
    <div class="kpis"><div><span>{t(("Our charge","हमारा चार्ज"))}</span><b>{price_label(s)}</b></div><div><span>{t(("Time","समय"))}</span><b>{t(s["time"])}</b></div><div><span>{t(("Payment","भुगतान"))}</span><b>{t(("After the work","काम के बाद"))}</b></div></div>
    <nav class="ptabs" aria-label="On this page"><a href="#how">{t(("How it works","काम कैसे होता है"))}</a><a href="#docs">{t(("Documents","दस्तावेज़"))}</a><a href="#price">{t(("Price","रेट"))}</a>{f'<a href="#faq">{t(("Questions","सवाल"))}</a>' if s["faq"] else ''}</nav>
    <div class="blk" id="how"><h2>{t(("How it works","काम कैसे होता है"))}</h2><ol class="tl">{steps}</ol></div>
    <div class="blk" id="docs"><h2>{t(("Documents you need","ज़रूरी दस्तावेज़"))}</h2><ul class="docs">{docs}</ul>
      <p class="callout">{t(("Clear photos from your phone are enough. Send them on WhatsApp.","फ़ोन से खींची साफ़ फ़ोटो काफ़ी हैं। WhatsApp पर भेज दें।"))}</p></div>
    <div class="blk" id="price"><h2>{t(("Price","रेट"))}</h2><table class="rates">{rates}</table><p class="callout">{note_pay}</p></div>
    {f'<div class="blk faq" id="faq" style="max-width:none"><h2>{t(("Questions","सवाल-जवाब"))}</h2>{faq}</div>' if s["faq"] else ''}
  </div>
  <aside class="apply" id="apply" aria-label="Apply">
    <h2>{t(("Apply for","आवेदन करें:"))} {t(s["name"])}</h2>
    <p class="sub">{t(("Leave your name and number. Our team will call you.","नाम और नंबर दें। हमारी टीम आपको कॉल करेगी।"))}</p>
    <div class="price-row"><b>{price_label(s)}</b>{unit}<span>{t(PAY_AFTER)}</span></div>
    {lead_form(s["slug"])}
    <div class="or">{t(("or","या"))}</div>
    <a class="btn b-line full" href="tel:+{PHONE}">{ic("phone")}{t(("Call","कॉल करें"))} {PHONE_SHOW}</a>
    {extra_link}
    <div class="who-help"><img src="/img/{'rudra' if s['cat'] in ('gst','itax','loan') else 'kritman' if s['cat']=='forms' else 'nihal'}.jpg" alt="" width="46" height="46"><div><b>{'Rudra Pratap Bhardwaj' if s['cat'] in ('gst','itax','loan') else 'Kritman Kumar' if s['cat']=='forms' else 'Nihal Bhardwaj'}</b><span>{t(("will handle your work","आपका काम देखेंगे"))}</span></div></div>
  </aside>
</div></section>
<section class="s alt" style="padding-top:56px"><div class="wrap"><div class="head"><h2>{t(("Related services","इनसे जुड़ी सेवाएँ"))}</h2></div><div class="related">{''.join(svc_card(x) for x in related)}</div></div></section>
</main>
<div class="mbar"><a class="btn b-yellow" href="#apply">{t(("Apply now","अभी आवेदन करें"))}</a><a class="btn b-line" href="tel:+{PHONE}">{ic("phone")}{t(("Call","कॉल"))}</a></div>
{footer()}'''
    write(f'services/{s["slug"]}.html', head(f'{s["name"][0]} in Ghazipur | Kashi Universe', s['lead'][0], f'/services/{s["slug"]}').replace('<body>','<body class="has-mbar">') + body)

# ---------------- JOBS PAGE ----------------
def jobs():
    body = f'''{header()}
<main id="main">
<section class="sp-hero" style="padding-bottom:20px"><div class="wrap"><div class="crumb"><a href="/">{t(("Home","होम"))}</a> / {t(("Government forms","सरकारी फ़ॉर्म"))}</div>
<h1 style="font-size:38px">{t(("Open government forms","खुले सरकारी फ़ॉर्म"))}</h1>
<p class="lead" style="color:var(--muted);margin-top:10px;max-width:680px">{t(("UP forms first, then all-India forms, with last dates. Tap a form to see dates, fees, age limit and posts. We fill any form from ₹199, paid after the form is filled.","पहले UP के फ़ॉर्म, फिर पूरे भारत के, आख़िरी तारीख़ के साथ। फ़ॉर्म पर टैप करें: तारीख़, फ़ीस, आयु सीमा और पद दिखेंगे। कोई भी फ़ॉर्म हम ₹199 से भरते हैं, भुगतान फ़ॉर्म भरने के बाद।"))}</p></div></section>
<section class="s" style="padding-top:20px"><div class="wrap">
  {sch_check_card()}
  <div class="toolbar"><input class="search" id="jobSearch" type="search" data-ph-en="Search forms, e.g. UP Police, UPTET, BPSC" data-ph-hi="फ़ॉर्म खोजें, जैसे UP Police, UPTET, BPSC" aria-label="Search"><span class="count" id="jobCount"></span></div>
  <div class="jobs" id="jobList"><div class="empty">{t(("Loading…","लोड हो रहा है…"))}</div></div>
  <div style="display:flex;justify-content:center;margin-top:20px"><button class="btn b-line" id="moreJobs" hidden>{t(("Show more forms","और फ़ॉर्म दिखाएँ"))}</button></div>
</div></section>
<section class="s alt" id="scholarship"><div class="wrap">
  <div class="head"><h2>{t(("Scholarships","छात्रवृत्ति"))}</h2><p>{t(("Open scholarships and current UP Scholarship work. We fill the form from ₹199, after the work.","खुली छात्रवृत्तियाँ और UP छात्रवृत्ति का चल रहा काम। फ़ॉर्म हम ₹199 से भरते हैं, काम के बाद।"))}</p></div>
  <div class="jobs" id="schList"><div class="empty">{t(("Loading…","लोड हो रहा है…"))}</div></div>
</div></section>
</main>
{footer()}'''
    write('jobs.html', head('Open Government Job Forms and Scholarships | Kashi Universe, Ghazipur', 'Latest open government job forms (UP and all-India) and scholarships with last dates, fees and age limits. We fill any form from ₹199.', '/jobs') + body)

PFMS = 'https://pfms.gov.in/SitePages/KnowYourPayment_Dw_NewNew.aspx'
IG_BIZ = 'https://www.instagram.com/kashiuniverse.in/'
IG_STU = 'https://www.instagram.com/studentupdate.in/'
def sch_check_card():
    return f'''<a class="pcheck" href="/scholarship-check"><span class="pc-ic" aria-hidden="true">₹</span>
<span class="pc-tx"><b>{t(("Has your scholarship money come?","स्कॉलरशिप का पैसा आया या नहीं?"))}</b><span>{t(("Check from home in 1 minute","घर बैठे 1 मिनट में चेक करें"))}</span></span>
<span class="btn b-yellow sm">{t(("Check now","अभी चेक करें"))}</span></a>'''

def scholarship_check():
    steps = [
        (("Write the name of your bank","अपने बैंक का नाम लिखें"), ("Start typing and pick your bank from the list.","टाइप करें और सूची से अपना बैंक चुनें।")),
        (("Enter your bank account number twice","बैंक खाता नंबर दो बार डालें"), ("The same number in both boxes.","दोनों बॉक्स में एक ही नंबर।")),
        (("Fill in the code shown and tap \u201cSend OTP\u201d","नीचे दिखा कोड भरें और \u201cSend OTP\u201d दबाएँ"), ("Type the letters exactly as shown.","अक्षर बिल्कुल वैसे ही लिखें जैसे दिखें।")),
        (("Enter the OTP from your bank-linked mobile and tap Search","बैंक से जुड़े मोबाइल पर आया OTP डालें और Search दबाएँ"), ("The OTP comes to the mobile number linked with your bank account.","OTP उसी मोबाइल पर आएगा जो बैंक खाते से जुड़ा है।")),
    ]
    st = ''.join(f'<li><span class="n">{i+1}</span><div><b>{t(a)}</b><span>{t(b)}</span></div></li>' for i,(a,b) in enumerate(steps))
    res = [
        ('ok','✅','Credit Success',("The money has reached your account.","पैसा खाते में आ गया है।")),
        ('way','🚚','Sent to Bank',("The money is on its way. Wait 2–3 days.","पैसा रास्ते में है। 2–3 दिन रुकिए।")),
        ('no','⏳',("Nothing shows","कुछ नहीं दिखा"),("The money has not been sent yet.","पैसा अभी भेजा नहीं गया है।")),
    ]
    rs = ''.join(f'<li class="r-{c}"><span class="e" aria-hidden="true">{e}</span><div><b>{t(l) if isinstance(l,tuple) else l}</b><span>{t(m)}</span></div></li>' for c,e,l,m in res)
    body = f'''{header()}
<main id="main" class="schk">
<section class="s"><div class="wrap narrow">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / <a href="/jobs#scholarship">{t(("Scholarships","छात्रवृत्ति"))}</a> / {t(("Check scholarship money","स्कॉलरशिप पैसा चेक"))}</div>
<h1>{t(("Has your scholarship money come?","स्कॉलरशिप का पैसा आया या नहीं?"))}</h1>
<p class="lead">{t(("UP Scholarship money is paid through PFMS. Check it with your bank account number.","UP स्कॉलरशिप का पैसा PFMS से आता है। अपने बैंक खाता नंबर से चेक करें।"))}</p>
<h2>{t(("4 simple steps on the PFMS website","PFMS वेबसाइट पर 4 आसान स्टेप"))}</h2>
<ol class="steps4">{st}</ol>
<a class="btn b-yellow full big" href="{PFMS}" target="_blank" rel="noopener">{t(("Check on PFMS","PFMS पर चेक करें"))}{ic("right")}</a>
<p class="small">{t(("Opens the official PFMS website (pfms.gov.in) in a new tab.","आधिकारिक PFMS वेबसाइट (pfms.gov.in) नए टैब में खुलेगी।"))}</p>
<h2>{t(("What the result means","रिज़ल्ट का मतलब"))}</h2>
<ul class="res">{rs}</ul>
<div class="warn" role="note"><b>⚠️ {t(("Do not tell your OTP to anyone.","अपना OTP किसी को मत बताइए।"))}</b> {t(("We never ask for your OTP.","हम कभी OTP नहीं माँगते।"))}</div>
<div class="help" id="help"><h2>{t(("Money not received, or a mistake in the form?","पैसा नहीं आया या फ़ॉर्म में गलती है?"))}</h2>
<p>{t(("Our team will help. Send your name and mobile number, and we will call you.","हमारी टीम मदद करेगी। नाम और मोबाइल नंबर भेजिए, हम कॉल करेंगे।"))}</p>
{lead_form("@Scholarship Help|स्कॉलरशिप सहायता")}
<p class="wa2">WhatsApp: <a href="https://wa.me/918317004490" target="_blank" rel="noopener">83170 04490</a> / <a href="https://wa.me/919559873009" target="_blank" rel="noopener">95598 73009</a></p></div>
<a class="ig" href="{IG_STU}" target="_blank" rel="noopener"><span class="ig-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></span><span><b>@studentupdate.in</b><span>{t(("Scholarship, result and vacancy updates in simple Hindi","स्कॉलरशिप, रिज़ल्ट और वैकेंसी अपडेट आसान हिंदी में"))}</span></span><em>{t(("Follow","फ़ॉलो करें"))}</em></a>
<p class="note">{t(("We are a private service centre, not a government department. This page only links to the official PFMS website; we do not ask for your account number or OTP here.","हम प्राइवेट सर्विस सेंटर हैं, सरकारी विभाग नहीं। यह पेज सिर्फ़ आधिकारिक PFMS वेबसाइट का लिंक देता है; हम यहाँ आपका खाता नंबर या OTP नहीं माँगते।"))}</p>
</div></section></main>
{footer()}'''
    write('scholarship-check.html', head('Scholarship money check (PFMS) | Kashi Universe', 'Check whether your UP scholarship money has come, with your bank account number on the official PFMS website. Simple 4 steps.', '/scholarship-check') + body)

HDFC_URL = 'https://www.buddy4study.com/page/hdfc-bank-parivartans-ecss-programme'
def hdfc_card():
    return f'''<div class="schcard"><b>{t(("HDFC Parivartan Scholarship 2026-27","HDFC परिवर्तन स्कॉलरशिप 2026-27"))}</b>
<span>{t(("Class 1 to PG · ₹15,000 to ₹75,000 · Last date 15 December","कक्षा 1 से PG तक · ₹15,000 से ₹75,000 तक · आख़िरी तारीख़ 15 दिसंबर"))}</span>
<a class="btn b-yellow" href="/hdfc-parivartan">{t(("See details","विवरण देखें"))}{ic("right")}</a></div>'''

def students():
    body = f'''{header()}
<main id="main" class="schk">
<section class="s"><div class="wrap narrow">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / {t(("Students","छात्र"))}</div>
<h1>{t(("Students","छात्र"))}</h1>
<p class="lead">{t(("Scholarships, forms and results, explained simply.","स्कॉलरशिप, फ़ॉर्म और रिज़ल्ट, आसान भाषा में।"))}</p>
<div class="tabcard"><span class="tbadge">{t(("NEW","नया"))} 🔥</span>
<h2>📱 {t(("Free Tablet: check your name and e-KYC","फ़्री टैबलेट: नाम और e-KYC चेक करें"))}</h2>
<p class="tsub">{t(("UP Free Tablet Yojana (Swami Vivekananda Yuva Sashaktikaran Yojana)","UP फ़्री टैबलेट योजना (स्वामी विवेकानंद युवा सशक्तिकरण योजना)"))}</p>
<a class="btn b-navy full" href="https://digishakti.up.gov.in" target="_blank" rel="noopener">{t(("Check your name","नाम चेक करें"))}{ic("right")}</a>
<p class="thow">{t(("Choose university → choose college → enter enrollment number → Search","यूनिवर्सिटी चुनें → कॉलेज चुनें → एनरोलमेंट नंबर डालें → Search"))}</p>
<a class="btn b-yellow full" href="https://digishakti.up.gov.in" target="_blank" rel="noopener">{t(("e-KYC status / do e-KYC","e-KYC स्टेटस / e-KYC करें"))}{ic("right")}</a>
<p class="thow">{t(("On the home page, tap “e-KYC through MeriPehchaan”","होमपेज पर “e-KYC through MeriPehchaan” वाला विकल्प दबाएँ"))}</p>
<p class="tnote">{t(("There is no form or fee for the tablet. Anyone asking for money is a fraud. Do not tell your OTP to anyone.","टैबलेट के लिए कोई फ़ॉर्म या फ़ीस नहीं है। कोई पैसे माँगे तो धोखा है। अपना OTP किसी को मत बताइए।"))}<br>
{t(("Name not found? Meet your college’s nodal officer; the college sends the data.","नाम नहीं मिला? अपने कॉलेज के नोडल अधिकारी से मिलें, डेटा कॉलेज ही भेजता है।"))}<br>
{t(("This is a link to the government portal. We are a private service centre, not a government department.","यह सरकारी पोर्टल का लिंक है। हम प्राइवेट सर्विस सेंटर हैं, सरकारी विभाग नहीं।"))}</p>
</div>
<div style="margin-top:18px">{sch_check_card()}</div>
<h2>🎓 {t(("Scholarships","स्कॉलरशिप"))}</h2>
{hdfc_card()}
<a class="morelink" href="/jobs#scholarship">{t(("All open scholarships","सभी खुली स्कॉलरशिप"))}{ic("right")}</a>
<a class="morelink" href="/jobs">{t(("Open government job forms","खुले सरकारी नौकरी फ़ॉर्म"))}{ic("right")}</a>
<a class="ig" href="{IG_STU}" target="_blank" rel="noopener"><span class="ig-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></span><span><b>@studentupdate.in</b><span>{t(("Scholarship, result and vacancy updates in simple Hindi","स्कॉलरशिप, रिज़ल्ट और वैकेंसी अपडेट आसान हिंदी में"))}</span></span><em>{t(("Follow","फ़ॉलो करें"))}</em></a>
</div></section></main>
{footer()}'''
    write('students.html', head('Students: scholarships and forms | Kashi Universe', 'Check scholarship money (PFMS), HDFC Parivartan Scholarship 2026-27 and open government forms.', '/students') + body)

def hdfc():
    amt = [(("Class 1 to 6","कक्षा 1 से 6"),"₹15,000"),(("Class 7 to 12, ITI, Diploma, Polytechnic","कक्षा 7 से 12, ITI, डिप्लोमा, पॉलिटेक्निक"),"₹18,000"),
           (("BA, BSc, BCom","BA, BSc, BCom"),"₹30,000"),(("Professional UG like B.Tech","B.Tech जैसे प्रोफ़ेशनल UG"),"₹50,000"),
           (("PG (MA, MSc, MCom)","PG (MA, MSc, MCom)"),"₹35,000"),(("Professional PG like MBA","MBA जैसे प्रोफ़ेशनल PG"),"₹75,000")]
    rows = ''.join(f'<tr><td>{t(a)}</td><td class="num">{v}</td></tr>' for a,v in amt)
    steps = [("Tap the “Open official form” button below (it opens on Buddy4Study)","नीचे “ऑफ़िशियल फ़ॉर्म खोलें” बटन दबाएँ (Buddy4Study पर खुलेगा)"),
             ("Register or log in","रजिस्टर या लॉगिन करें"),("Verify with Aadhaar","आधार से वेरिफ़ाई करें"),
             ("Choose the category for your class","अपनी कक्षा वाली कैटेगरी चुनें"),("Fill in the form and tap Submit","फ़ॉर्म भरें और Submit दबाएँ")]
    st = ''.join(f'<li><span class="n">{i+1}</span><div><b>{t(x)}</b></div></li>' for i,x in enumerate(steps))
    wa_en = 'https://wa.me/{n}?text=' + 'HDFC%20Parivartan%20form%20bharwana%20hai'
    body = f'''{header()}
<main id="main" class="schk">
<section class="s"><div class="wrap narrow">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / <a href="/students">{t(("Students","छात्र"))}</a> / HDFC Parivartan</div>
<h1>{t(("HDFC Parivartan Scholarship 2026-27","HDFC परिवर्तन स्कॉलरशिप 2026-27"))}</h1>
<p class="lead">{t(("Class 1 to PG · ₹15,000 to ₹75,000 a year · Last date 15 December 2026","कक्षा 1 से PG तक · ₹15,000 से ₹75,000 सालाना · आख़िरी तारीख़ 15 दिसंबर 2026"))}</p>
<a class="jump" href="#help">{t(("Can’t fill it yourself? We will fill it for you","ख़ुद नहीं भर पा रहे? हम भर देंगे"))}{ic("right")}</a>
<h2>{t(("How much you get","कितना मिलेगा"))}</h2>
<table class="amt"><thead><tr><th>{t(("Class / course","कक्षा / कोर्स"))}</th><th>{t(("Amount","राशि"))}</th></tr></thead><tbody>{rows}</tbody></table>
<h2>{t(("Conditions","शर्तें"))}</h2>
<ul class="conds"><li>{t(("At least 55% marks in your last exam","पिछली परीक्षा में कम से कम 55% अंक"))}</li><li>{t(("Family income ₹2.5 lakh a year or less","घर की सालाना आमदनी ₹2.5 लाख या कम"))}</li></ul>
<h2>{t(("How to fill it","कैसे भरें"))}</h2>
<ol class="steps4">{st}</ol>
<p class="okline">✅ {t(("No biometric, nothing to submit at school, everything is online.","न बायोमेट्रिक, न स्कूल में जमा करना, सब ऑनलाइन।"))}</p>
<a class="btn b-navy full big" href="{HDFC_URL}" target="_blank" rel="noopener">{t(("Open official form","ऑफ़िशियल फ़ॉर्म खोलें"))}{ic("right")}</a>
<p class="small">{t(("Opens the official scholarship page on Buddy4Study in a new tab. Check the last date there too.","Buddy4Study पर स्कॉलरशिप का ऑफ़िशियल पेज नए टैब में खुलेगा। आख़िरी तारीख़ वहाँ भी देख लें।"))}</p>
<div class="help hbig" id="help">
<h2>{t(("Can’t fill it yourself? We will fill it 🤝","ख़ुद नहीं भर पा रहे? हम भर देंगे 🤝"))}</h2>
<p class="fee">{t(("Service charge ₹250, paid after the form is complete","सेवा शुल्क ₹250, पैसा फ़ॉर्म पूरा होने के बाद"))}</p>
<form data-lead novalidate>
  <div class="field"><label for="h-n">{t(("Your name","आपका नाम"))}</label><input id="h-n" name="name" autocomplete="name" required><span class="msg">{t(("Please write your name","कृपया नाम लिखें"))}</span></div>
  <div class="field"><label for="h-m">{t(("Mobile number","मोबाइल नंबर"))}</label><input id="h-m" name="mobile" inputmode="numeric" autocomplete="tel" maxlength="13" required><span class="msg">{t(("Enter a 10-digit mobile number","10 अंकों का मोबाइल नंबर लिखें"))}</span></div>
  <div class="field"><label for="h-s">{t(("Scholarship","स्कॉलरशिप"))}</label><select id="h-s" name="service">
    <option value="@HDFC Parivartan Scholarship|HDFC परिवर्तन स्कॉलरशिप" selected>HDFC Parivartan / HDFC परिवर्तन</option>
    <option value="@Other scholarship|दूसरी स्कॉलरशिप">Other scholarship / दूसरी स्कॉलरशिप</option></select></div>
  <button class="btn b-yellow full" type="submit"><span class="lbl">{t(("Send request","अनुरोध भेजें"))}</span></button>
  <div class="done" hidden role="status"></div>
  <p class="tiny">{t(("Only your name and mobile. We never ask for Aadhaar number, OTP or passwords here.","सिर्फ़ नाम और मोबाइल। हम यहाँ आधार नंबर, OTP या पासवर्ड कभी नहीं माँगते।"))}</p>
</form>
<p class="wa2">WhatsApp: <a href="{wa_en.format(n="918317004490")}" target="_blank" rel="noopener">83170 04490</a> / <a href="{wa_en.format(n="919559873009")}" target="_blank" rel="noopener">95598 73009</a></p>
</div>
<p class="note">{t(("Students are selected by HDFC Bank; we give no guarantee. We are a private service centre and have no connection with HDFC Bank.","चयन HDFC बैंक करता है, हम कोई गारंटी नहीं देते। हम प्राइवेट सर्विस सेंटर हैं, HDFC बैंक से कोई संबंध नहीं।"))}</p>
</div></section></main>
{footer()}'''
    write('hdfc-parivartan.html', head('HDFC Parivartan Scholarship 2026-27: amount, eligibility, how to apply | Kashi Universe', 'HDFC Parivartan ECSS 2026-27: ₹15,000 to ₹75,000, 55% marks, income up to ₹2.5 lakh, last date 15 December 2026. Steps and official link. We fill it for ₹250 after the work.', '/hdfc-parivartan') + body)

LEGAL = [('terms','Terms and Conditions','terms'),('privacy-policy','Privacy Policy','privacy-policy'),('refund-policy','Refund and Cancellation Policy','refund-policy')]
def legal():
    import markdown
    data = json.load(open(os.path.join(os.path.dirname(__file__), 'legal.json')))
    for slug, title, key in LEGAL:
        html = markdown.markdown(data[key], extensions=['tables'])
        body = f'''{header()}<main id="main"><section class="s"><div class="wrap legal">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / {E(title)}</div>{html}</div></section></main>{footer()}'''
        write(slug + '.html', head(title + ' | Kashi Universe', title + ' of Kashi Tax & Business Services (Kashi Universe), Ghazipur, Uttar Pradesh.', '/' + slug) + body)
    body = f'''{header()}<main id="main"><section class="s"><div class="wrap legal">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / Contact us</div>
<h1>Contact us</h1>
<p><b>Kashi Tax &amp; Business Services</b> (Kashi Universe)<br>Proprietor: Pragati Bhardwaj<br>Udyam: UDYAM-UP-30-0075270</p>
<h2>Office</h2><p>Near Harishchandra PG College, Kashi Library, Jakhanian, Ghazipur, Uttar Pradesh 275203</p>
<h2>Phone and WhatsApp</h2><p><a href="tel:+{PHONE}">{PHONE_SHOW}</a></p>
<h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Working hours</h2><p>Monday to Saturday, 10 AM to 7 PM. Messages on WhatsApp are answered between 9 AM and 9 PM.</p>
<h2>About us</h2><p>We are a private service centre in Ghazipur. We help with GST, income tax returns, business registration, loan papers, government documents and online forms. We are not a government office; we fill and submit forms on the official websites for our customers.</p>
<p>See also: <a href="/terms">Terms and Conditions</a> · <a href="/privacy-policy">Privacy Policy</a> · <a href="/refund-policy">Refund and Cancellation Policy</a></p>
</div></section></main>{footer()}'''
    write('contact-us.html', head('Contact us | Kashi Universe', 'Address, phone, email and working hours of Kashi Tax & Business Services, Ghazipur.', '/contact-us') + body)

def delete_account():
    wa_msg = "Namaste, mujhe apna Kashi Universe account delete karwana hai. Mera registered mobile number: "
    steps_app = [(("Open the Kashi Universe app and tap Menu","Kashi Universe ऐप खोलें और मेनू दबाएँ"),),
                 (("Scroll down and tap “Delete my account”","नीचे जाकर “मेरा खाता हटाएँ” दबाएँ"),),
                 (("Tap Delete to confirm","पक्का करने के लिए हटाएँ दबाएँ"),)]
    st = ''.join(f'<li><span class="n">{i+1}</span><div><b>{t(a[0])}</b></div></li>' for i,a in enumerate(steps_app))
    body = f"""{header()}<main id="main"><section class="s"><div class="wrap narrow legal">
<div class="crumb"><a href="/">{t(("Home","होम"))}</a> / {t(("Delete your account","खाता हटाएँ"))}</div>
<h1>{t(("Delete your Kashi Universe account","अपना Kashi Universe खाता हटाएँ"))}</h1>
<p class="lead">{t(("Kashi Universe app by Kashi Tax &amp; Business Services, Ghazipur. You can delete your account and data at any time.","Kashi Universe ऐप (Kashi Tax &amp; Business Services, ग़ाज़ीपुर)। आप कभी भी अपना खाता और डेटा हटा सकते हैं।"))}</p>
<h2>{t(("In the app","ऐप में"))}</h2>
<ol class="steps4">{st}</ol>
<h2>{t(("Without the app","बिना ऐप के"))}</h2>
<p>{t(("Send us a request from your registered mobile number. We delete the account within 7 days and confirm on WhatsApp or email.","अपने रजिस्टर्ड मोबाइल नंबर से हमें रिक्वेस्ट भेजें। हम 7 दिन के अंदर खाता हटाकर WhatsApp या ईमेल पर बता देंगे।"))}</p>
<p><a class="btn b-green" href="https://wa.me/{PHONE}?text={wa_msg.replace(' ', '%20')}" target="_blank" rel="noopener">{t(("Request on WhatsApp","WhatsApp पर रिक्वेस्ट भेजें"))}</a>
<a class="btn b-line" href="mailto:{EMAIL}?subject=Delete%20my%20Kashi%20Universe%20account">{t(("Request by email","ईमेल से रिक्वेस्ट भेजें"))}</a></p>
<h2>{t(("What is deleted","क्या हटेगा"))}</h2>
<ul><li>{t(("Your profile (name, mobile number, email)","आपकी प्रोफ़ाइल (नाम, मोबाइल नंबर, ईमेल)"))}</li>
<li>{t(("Your requests, uploaded documents and messages","आपकी रिक्वेस्ट, डाले गए दस्तावेज़ और मैसेज"))}</li>
<li>{t(("Notifications and Kashi Coins","नोटिफ़िकेशन और काशी कॉइन्स"))}</li></ul>
<h2>{t(("What we may keep","क्या रखा जा सकता है"))}</h2>
<p>{t(("Payment receipts in our account books, for as long as tax law requires. Nothing else.","हमारे हिसाब-किताब में भुगतान की रसीदें, जितने समय तक टैक्स क़ानून कहता है। इसके अलावा कुछ नहीं।"))}</p>
<p>{t(("Only want some documents removed? Ask us on WhatsApp; you do not have to delete the account.","सिर्फ़ कुछ दस्तावेज़ हटवाने हैं? WhatsApp पर बताएँ, खाता हटाना ज़रूरी नहीं।"))}</p>
<p>See also: <a href="/privacy-policy">Privacy Policy</a> · <a href="/contact-us">Contact us</a></p>
</div></section></main>{footer()}"""
    write('delete-account.html', head('Delete your account | Kashi Universe', 'How to delete your Kashi Universe account and data: in the app or by request on WhatsApp or email.', '/delete-account') + body)

def not_found():
    body = f'''{header()}<main id="main"><section class="s"><div class="wrap" style="text-align:center;max-width:640px">
<h1 style="font-size:36px">{t(("This page is not here","यह पेज नहीं मिला"))}</h1>
<p style="color:var(--muted);margin:12px 0 24px">{t(("The link may be old. Go to the home page, or tell us on WhatsApp what you need.","लिंक पुराना हो सकता है। होम पेज पर जाएँ, या WhatsApp पर बताएँ क्या चाहिए।"))}</p>
<a class="btn b-yellow" href="/">{t(("Go to home page","होम पेज पर जाएँ"))}</a></div></section></main>{footer()}'''
    write('404.html', head('Page not found | Kashi Universe', 'Kashi Universe, Ghazipur', '/404') + body)

if __name__ == '__main__':
    shutil.copy('style.css', os.path.join(OUT, 'style.css'))
    shutil.copy('site.js', os.path.join(OUT, 'site.js'))
    shutil.copy('fp.min.js', os.path.join(OUT, 'fp.min.js'))
    open(os.path.join(OUT, '_headers'), 'w').write("/*\n  Cache-Control: public, max-age=0, must-revalidate\n/img/*\n  Cache-Control: public, max-age=86400\n")
    home(); jobs(); not_found(); catalog_page(); legal(); scholarship_check(); students(); hdfc(); delete_account()
    for s in S: service(s)
    print('built', len(S) + 3, 'pages')
