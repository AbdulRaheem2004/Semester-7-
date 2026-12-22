"""Build exam counts and teacher charts from the questions-only edition."""
import json, re
from collections import Counter, defaultdict
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parents[1]
reports=root/'reports'
data=json.loads((root/'data/questions.json').read_text('utf8'))
def page(name):
    return Canvas(str(reports/(name+'.pdf')),pagesize=(595,842))
def label(x,y,s,size=10,bold=False,color='#173854'):
    c.setFillColor(HexColor(color))
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.drawString(x,y,s)
def group(q):
    if 'quiz' in q['exam_type'].lower():return 'Quizzes'
    if q['year']=='Unknown':return 'Fragments'
    if 'Final' in q['exam_type']:return 'Finals'
    return 'Other exams'
def table(code):
    rows=[q for q in data if q['course']==code]
    sets={q['id'].rsplit('-Q',1)[0].split('-Task')[0]:group(q) for q in rows}
    n=Counter(sets.values())
    return [code,n['Finals'],n['Other exams'],n['Finals']+n['Other exams'],n['Quizzes'],n['Fragments'],len(rows),sum(q['needs_review'] for q in rows)]
courses=sorted(set(q['course'] for q in data))
rows=[table(code) for code in courses]
rows.append(['Total']+[sum(col) for col in list(zip(*rows))[1:]])
title='Paper Set Count Report'
c=page(title)
label(36,784,'FAST PESHAWAR    /    SIX COURSES',10,True,'#007466')
label(36,740,title,23,True)
head=['Course','Finals','Other exams','Exams','Quizzes','Fragments','Records','Review']
md=['# '+title,'','| '+' | '.join(head)+' |','|---|'+'---:|'*7]
for i,row in enumerate([head]+rows):
    y=684-i*34
    if i:md.append('| '+' | '.join(map(str,row))+' |')
    for x,value in zip([36,105,158,239,300,363,437,506],row):
        label(x,y,str(value),9 if not i else 11,i in (0,len(rows)), '#007466' if i in (0,len(rows)) else '#173854')
    c.setStrokeColor(HexColor('#d5e3ea'))
    c.line(36,y-11,558,y-11)
notes=['Each dated exam counts once, including partial sets. Alternate photos and pages add no sets.',
'Other exams include sessionals, midterms and the 2018 lab exam. Quizzes are separate.',
'Two undated Algorithms groups lack reliable headers. They are excluded from exam totals.',
'Records include missing-question placeholders. Review covers uncertain wording or metadata.',
'CS3004 includes older OOAD theory. CS4001 includes Professional Issues in IT.',
'PPIT finals on file are Spring and Fall 2021, Spring 2022 and Fall 2023.',
'No verified 2025 or 2026 PPIT final appears in the saved archive.']
label(36,384,'Counting rules and gaps',15,True)
for i,s in enumerate(notes):label(36,350-26*i,s,10)
c.save()
(reports/(title+'.md')).write_text('\n'.join(md+['']+['- '+s for s in notes])+'\n',encoding='utf8',newline='\n')
print(rows[-1])
c=page('Topic Share by Teacher')
groups=defaultdict(Counter)
for q in data:
    if 'missing' in q.get('review_note','').lower():continue
    for teacher in re.split(r' \| |, | & | and ',q['teacher']):
        t=re.sub(r'^(Dr\.? |Mr\.? |Ms\.? |Engr\. )','',teacher)
        t={'M Amin':'Muhammad Amin','M. Amin':'Muhammad Amin','M. Usman Abbasi':'Usman Abbasi','Shahzeb':'Shahzeb Khan','M. Taimoor Khan':'Taimoor Khan'}.get(t,t)
        groups[q['course'],t][q['topic']]+=1
for (code,t),counts in sorted(groups.items()):
    n=sum(counts.values())
    for start in range(0,len(counts),23):
        label(35,790,code+'    /    TOPIC SHARE BY TEACHER',10,True,'#007466')
        label(35,750,t,22,True)
        label(35,725,f'{n} records across {len(counts)} topics   /   Share of questions, irrespective of marks',10)
        for i,(topic,num) in enumerate(counts.most_common()[start:start+23]):
            y=680-i*26
            size=min(10,10*278/max(1,c.stringWidth(topic,'Helvetica',10)))
            label(35,y,topic,size)
            for color,w in [('#e5edf0',145),('#007466',145*num/n)]:
                c.setFillColor(HexColor(color))
                c.rect(323,y-1,w,9,fill=1,stroke=0)
            label(478,y,f'{num}   ({100*num/n:.1f}%)',9,True)
        label(35,49,'Joint papers count once per listed teacher. Missing-page placeholders are excluded.',9)
        label(35,32,'Includes partial questions and quizzes. Topic labels follow data/questions.json.',9)
        c.showPage()
c.save()
