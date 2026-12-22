"""Generate questions PDF exclusively from the reviewed JSON and its figure crops."""
from pathlib import Path
from html import escape
from itertools import groupby
from collections import Counter
import json
import pymupdf as pdf

root=Path(__file__).resolve().parents[1]
data=json.loads((root/'data/questions.json').read_text('utf8'))
names={'CS2009':'Design and Analysis of Algorithms','CS3002':'Information Security','CS3004':'Software Design and Analysis','CS4001':'Professional Practices in IT','EE2003':'Computer Organization and Assembly Language','EL2003':'Computer Organization and Assembly Language Lab'}
page=pdf.paper_rect('a4')
body=page+(43,54,-43,-54)
target=root/'reports/Question Compendium.pdf'
doc=pdf.open()
toc=[]
repeats=Counter((q['course'],' '.join(q['text'].lower().split())) for q in data)
css="""body{font:10pt sans-serif;color:#162c42;line-height:1.35}h1{font-size:20pt;color:#143155}h2{font-size:13pt;color:#007166;margin-bottom:3pt}div{color:#465870;font-size:9pt}p{margin-top:5pt}b{color:#993b17}"""
for code,rows in groupby(sorted(data,key=lambda q:(q['course'],q['topic'],str(q['year']),q['id'])),lambda q:q['course']):
    rows=list(rows)
    toc.append([1,code+'  '+names[code],len(doc)+1])
    html=f'<h1>{names[code]}</h1><div>{len(rows)} question records  /  {sum(q["needs_review"] for q in rows)} flagged for review</div>'
    for q in rows:
        times=repeats[code,' '.join(q['text'].lower().split())]
        flags=' &nbsp; <b>Review</b>' if q['needs_review'] else ''
        if times>1 and len(q['text'])>30: flags+=f' &nbsp; {times} identical entries'
        meta=f"{q['teacher']} | {q['exam_type']} | {q['year']} | Q{q['question_no']} | Marks {q['marks'] if q['marks'] is not None else 'unspecified'}"
        text=escape(q['text']).replace('\n','<br>').replace('  ',' &nbsp;')
        html+=f'<h2>{escape(q["topic"])}</h2><div>{escape(meta)}{flags}</div><p>{text}</p>'
        if q.get('review_note'):
            html+=f'<div>{escape(q["review_note"])}</div>'
        if q.get('printed_course'):
            html+=f'<div>Printed course: {escape(q["printed_course"])}</div>'
        if q.get('figure'):
            im=pdf.Pixmap(str(root/q['figure']))
            width=min(460,570*im.width/im.height)
            html+=f'<img src="{q["figure"]}" style="width:{width}pt">'
    story=pdf.Story(html=html,user_css=css,archive=pdf.Archive(str(root)))
    more=True
    while more:
        pg=doc.new_page(width=page.width,height=page.height)
        more,_=story.place(body)
        import io
        buf=io.BytesIO()
        writer=pdf.DocumentWriter(buf)
        device=writer.begin_page(page)
        story.draw(device)
        writer.end_page()
        writer.close()
        with pdf.open(stream=buf.getvalue(),filetype='pdf') as sheet:
            pg.show_pdf_page(page,sheet,0)
        pg.insert_text((49,34),f'FAST PESHAWAR    /    {code}     +     QUESTIONS ONLY',fontsize=9,color=(0,.39,.37))
        pg.insert_text((49,815),f'PARTIAL EDITION     /     {len(data)} records across six courses',fontsize=8)
        pg.insert_text((520,815),str(len(doc)),fontsize=9)
doc.set_toc(toc)
assert sum(p.get_text().count('| Marks ') for p in doc)==len(data)
assert sum(len(p.get_image_info()) for p in doc)==sum('figure' in q for q in data)
doc.save(target,garbage=4,deflate=True)
print(len(doc),'pages',len(data),'records')
