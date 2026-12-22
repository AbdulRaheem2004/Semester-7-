"""Render the reviewed, partial question dataset without using legacy OCR."""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import quote

root=Path(__file__).resolve().parents[1]
items=json.loads((root/'data/questions.json').read_text(encoding='utf-8'))
ids=[q['id'] for q in items]
if len(ids)!=len(set(ids)): raise ValueError('Duplicate question IDs')
for q in items:
    for p in q['source_images']:
        if not (root/p).is_file(): raise ValueError(f'Missing source: {p}')
counts=Counter(q['course'] for q in items)
repeats=Counter((q['course'],' '.join(q['text'].lower().split())) for q in items)
out=['# Visually reviewed questions — work in progress','','This is a partial dataset, not a complete compendium. Generated only from `data/questions.json`. Original papers remain in `sem7/`; uncertain wording is marked and flagged for review.','']
for q in sorted(items,key=lambda q:(q['course'],q['topic'],str(q['year']),q['exam_type'],q['teacher'],int(q['question_no'].split()[0]) if q['question_no'].split()[0].isdigit() else 999)):
    out += [f"## {q['id']}",'',f"{q['course']} | {q['teacher']} | {q['exam_type']} | {q['year']} | Question {q['question_no']} | Marks: {q['marks'] if q['marks'] is not None else 'not legible or not stated'}",'',q['text'],'',f"Topic: {q['topic']} | Needs review: {'yes' if q['needs_review'] else 'no'}",'']
    if q.get('review_note'):
        out += [q['review_note'],'']
    if q.get('printed_course'):
        out += ['Printed course: '+q['printed_course'],'']
    if q.get('figure'):
        if not (root/q['figure']).is_file(): raise ValueError(q['figure'])
        out += [f"![Printed figure](../{quote(q['figure'])})",'']
    times=repeats[q['course'],' '.join(q['text'].lower().split())]
    if times>1 and len(q['text'])>30:
        out.extend([f'Identical wording across {times} records.', ''])
    for source in q['source_images']:
        out += [f"[Original scan](../{'/'.join(quote(part) for part in source.split('/'))})",'']
(root/'reports/Visually Reviewed Questions - IN PROGRESS.md').write_text('\n'.join(out),encoding='utf-8')
(root/'reports/Question Compendium.md').write_text('\n'.join(out),encoding='utf-8')
review=['# Questions needing review','','This list covers only the current partial dataset. Images may include handwritten annotations in the original scan; the extracted question text excludes them.','']
for q in items:
    if not q['needs_review']: continue
    review += [f"## {q['id']}",'',q['text'],'']
    if q.get('review_note'):
        review += [q['review_note'],'']
    if q.get('figure'):
        review += [f"![Printed figure]({quote(q['figure'])})",'']
    for source in q['source_images']:
        rel='/'.join(quote(part) for part in source.split('/'))
        review += [f'![Original source scan]({rel})','']
(root/'review.md').write_text('\n'.join(review),encoding='utf-8')
print('Question counts:', dict(counts),'total:',len(items),'need review:',sum(q['needs_review'] for q in items))

scans={p.relative_to(root).as_posix() for p in (root/'sem7').rglob('*.jpg') if 'Course Contenets' not in p.parts}
used={p for q in items for p in q['source_images']}
lines=['# Scan coverage','',f'{len(items)} records reference {len(used)} of {len(scans)} images. A reference can cover only part of a page. Alternate copies are included.', '', '## Images without a question reference','']
for p in sorted(scans-used):
    lines.append(f'- [{p}](../{quote(p)})')
(root/'data/coverage.md').write_text('\n'.join(lines)+'\n',encoding='utf8',newline='\n')
