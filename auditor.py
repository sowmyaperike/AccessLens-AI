from bs4 import BeautifulSoup

def audit(html):
    s=BeautifulSoup(html,'html.parser'); issues=[]
    def add(rule,severity,element,fix):
        issues.append(dict(rule=rule,severity=severity,element=str(element)[:500],fix=fix))
    if not s.html or not s.html.get('lang'): add('Document language','Medium','<html>','Set the correct lang attribute, e.g. lang="en".')
    if not s.title or not s.title.get_text(strip=True): add('Page title','Medium','<title>','Provide a descriptive page title.')
    for e in s.find_all('img'):
        if not e.has_attr('alt'): add('Missing image alternative','High',e,'Add meaningful alt text, or alt="" for decorative images.')
    def named(e):
        return bool(e.get_text(strip=True) or e.get('aria-label','').strip() or any(s.find(id=x) and s.find(id=x).get_text(strip=True) for x in e.get('aria-labelledby','').split()) or any(i.get('alt','').strip() for i in e.find_all('img')))
    for e in s.find_all(['button','a']):
        if e.name=='a' and not e.has_attr('href'): continue
        if not named(e): add('Missing accessible name','High',e,'Add descriptive visible text or an appropriate aria-label.')
    for e in s.find_all(['input','select','textarea']):
        if e.get('type','').lower() in ['hidden','submit','reset']: continue
        if e.name=='input' and e.get('type','').lower() in ['button','image']:
            if not (named(e) or (e.get('alt','').strip() if e.get('type','').lower()=='image' else e.get('value','').strip())): add('Missing input button name','High',e,'Provide a descriptive value or image alternative text.')
            continue
        label=s.find('label',attrs={'for':e['id']}) if e.get('id') else None
        if not (named(e) if e.name=='input' else e.get('aria-label') or any(s.find(id=x) and s.find(id=x).get_text(strip=True) for x in e.get('aria-labelledby','').split())) and not (label and label.get_text(strip=True)) and not (e.find_parent('label') and e.find_parent('label').get_text(strip=True)): add('Missing form label','High',e,'Associate a descriptive label using matching for and id attributes.')
    prev=0
    for e in s.find_all(['h1','h2','h3','h4','h5','h6']):
        level=int(e.name[1]);
        if level>prev+1: add('Heading level jump','Low',e,'Review heading hierarchy; avoid skipping levels when possible.')
        prev=level
    weights={'High':10,'Medium':5,'Low':2}
    return max(0,100-sum(weights[i['severity']] for i in issues)),issues
