"""Synchronize JATS staging with v34 Markdown; validate against installed NLM JATS 1.3 archiving DTD.
No publisher metadata fabricated. DTD success is not PMC approval or style validation."""
from pathlib import Path
import re, json, hashlib, csv
from lxml import etree as E
import Bio.Entrez
from PIL import Image
P=Path(__file__).resolve().parent
M=P/'manuscript_draft_v34.md'
X=P/'manuscript_STAGING_NOT_FOR_DEPOSIT_v34.xml'
XL='http://www.w3.org/1999/xlink'
DTD=Path(Bio.Entrez.__file__).parent/'DTDs'/'JATS-archivearticle1-3-mathml3.dtd'
def sub(p,tag,text=None,**attrs):
    e=E.SubElement(p,tag,**attrs);e.text=text;return e

def inline(p,t):
    t=t.replace('**','').replace('`',''); prev=None;last=0
    for m in re.finditer(r'\[(\d+(?:[–,]\d+)*)\]',t):
        if prev is None:p.text=t[last:m.start()]
        else:prev.tail=t[last:m.start()]
        nums=[]
        for v in m.group(1).split(','):
            if '–' in v:
                a,b=map(int,v.split('–'));nums.extend(range(a,b+1))
            else:nums.append(int(v))
        prev=sub(p,'xref',m.group(),**{'ref-type':'bibr','rid':' '.join(f'R{n}' for n in nums)});last=m.end()
    if prev is None:p.text=t
    else:prev.tail=t[last:]

def build():
    lines=M.read_text().splitlines(); root=E.Element('article',{'article-type':'review-article','dtd-version':'1.3','{http://www.w3.org/XML/1998/namespace}lang':'en'},nsmap={'xlink':XL})
    root.append(E.Comment('PROVISIONAL; NOT FOR DEPOSIT. No final author, journal, DOI, date or rights metadata.'))
    front=sub(root,'front');sub(front,'journal-meta');am=sub(front,'article-meta');sub(sub(am,'title-group'),'article-title',lines[0][2:]);abstract=sub(am,'abstract');body=sub(root,'body');back=sub(root,'back');rl=sub(back,'ref-list');sub(rl,'title','References')
    parent=body;section=None; i=1;secnum=0; refs=False; tables=0
    while i<len(lines):
        line=lines[i].strip();i+=1
        if not line:continue
        if line.startswith('## References'):
            refs=True;continue
        if refs:
            m=re.fullmatch(r'(\d+)\. (.*)',line);assert m,line
            n,t=m.groups();r=sub(rl,'ref',id='R'+n);sub(r,'label',n);sub(r,'mixed-citation',t);continue
        if line.startswith('## Abstract'):parent=abstract;continue
        if line.startswith('## '):
            secnum+=1;section=sub(body,'sec',id=f'S{secnum}');sub(section,'title',line[3:]);parent=section;continue
        if line.startswith('### '):
            assert section is not None; secnum+=1;parent=sub(section,'sec',id=f'S{secnum}');sub(parent,'title',line[4:]);continue
        if line.startswith('|'):
            vals=[line.strip('|').split('|')];assert re.fullmatch(r'[|:\- ]+',lines[i]);i+=1
            while i<len(lines) and lines[i].startswith('|'):vals.append(lines[i].strip('|').split('|'));i+=1
            tables+=1;wrap=sub(parent,'table-wrap',id=f'T{tables}');sub(wrap,'label',f'Table {tables}');sub(sub(wrap,'caption'),'p','Candidate 24-month mortality estimates; human verification pending.');tab=sub(wrap,'table');head=sub(tab,'thead');tb=sub(tab,'tbody')
            for j,row in enumerate(vals):
                tr=sub(head if j==0 else tb,'tr')
                for v in row:inline(sub(tr,'th' if j==0 else 'td'),v.strip())
            continue
        if line=='![Candidate 24-month mortality forest plot](forest_provisional_v12.png)':continue # encoded in preceding results paragraph
        if line.startswith('Figure 1 shows'):
            f=sub(parent,'fig',id='F1');sub(f,'label','Figure 1');sub(sub(f,'caption'),'p','Candidate 24-month mortality HRs; modified Hartung–Knapp pooled interval. Original independent figure; shared AllMeta core subsequently cross-checked. Search and human review incomplete.');sub(f,'alt-text','COAPT 0.62 (0.46–0.82); MITRA-FR 1.02 (0.70–1.50); RESHAPE-HF2 0.73 (0.51–1.05); pooled 0.76 (0.40–1.42).');sub(f,'graphic',**{'{'+XL+'}href':'forest_provisional_v12.tif'})
        inline(sub(parent,'p'),line)
    E.ElementTree(root).write(str(X),encoding='UTF-8',xml_declaration=True,pretty_print=False)
    return root

def validate():
    root=E.parse(str(X));dtd=E.DTD(str(DTD));ok=dtd.validate(root)
    ids=root.xpath('//@id'); assert len(ids)==len(set(ids)); refs=root.xpath('//ref/@id'); used={r for s in root.xpath('//xref[@ref-type="bibr"]/@rid') for r in s.split()};assert used<=set(refs)
    assert len(refs)==37 and len(root.xpath('//table/tbody/tr'))==3
    assert root.xpath('//fig/alt-text/text()') and not root.xpath('//contrib-group|//article-id|//pub-date|//issn')
    for href in root.xpath('//graphic/@xlink:href',namespaces={'xlink':XL}):
        with Image.open(P/href) as im:assert im.format=='TIFF' and im.info['dpi'][0]>=600
    # exact reference text and body content retention; no stale v12 body
    source=M.read_text(); expected=[re.sub(r'^\d+\. ','',l) for l in source.split('## References',1)[1].splitlines() if re.match(r'^\d+\. ',l)]; assert expected==root.xpath('//mixed-citation/text()')
    for phrase in ['1.54 × 10⁻⁸','506 randomized','23% with EROA','not for submission','42 people']:
        assert phrase in ''.join(root.getroot().itertext()),phrase
    return {'xml_well_formed':True,'dtd_valid':ok,'dtd_name':DTD.name,'dtd_sha256':hashlib.sha256(DTD.read_bytes()).hexdigest(),'dtd_errors':[str(e) for e in dtd.error_log],'reference_count':len(refs),'references_cited':len(used),'uncited_references':sorted(set(refs)-used),'reference_text_exact':True,'all_xrefs_resolve':True,'missing_metadata_intentionally_omitted':True,'figure_dpi_checked':600,'human_signoff':False,'pmc_style_checker':'not run','deposit_ready':False,'manuscript_sha256':hashlib.sha256(M.read_bytes()).hexdigest(),'xml_sha256':hashlib.sha256(X.read_bytes()).hexdigest()}
if __name__=='__main__':
    build();r=validate();(P/'publication_gate_v34.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
