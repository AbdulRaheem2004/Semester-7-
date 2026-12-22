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
out=['# Visually reviewed questions — work in progress','','This is a partial dataset, not a complete compendium. Generated only from `data/questions.json`. Original papers remain in `sem7/`; uncertain wording is marked and flagged for review.','']
for q in sorted(items,key=lambda q:(q['course'],q['year'],q['exam_type'],q['teacher'],q['question_no'])):
    out += [f"## {q['id']}",'',f"{q['course']} | {q['teacher']} | {q['exam_type']} | {q['year']} | Question {q['question_no']} | Marks: {q['marks'] if q['marks'] is not None else 'not legible or not stated'}",'',q['text'],'',f"Topic: {q['topic']} | Needs review: {'yes' if q['needs_review'] else 'no'}",'']
    for source in q['source_images']:
        out += [f"[Original scan](../{'/'.join(quote(part) for part in source.split('/'))})",'']
(root/'reports/Visually Reviewed Questions - IN PROGRESS.md').write_text('\n'.join(out),encoding='utf-8')
review=['# Questions needing review','','This list covers only the current partial dataset. Images may include handwritten annotations in the original scan; the extracted question text excludes them.','']
for q in items:
    if not q['needs_review']: continue
    review += [f"## {q['id']}",'',q['text'],'']
    for source in q['source_images']:
        rel='/'.join(quote(part) for part in source.split('/'))
        review += [f'![Original source scan]({rel})','']
(root/'review.md').write_text('\n'.join(review),encoding='utf-8')
print('Question counts:', dict(counts),'total:',len(items),'need review:',sum(q['needs_review'] for q in items))
