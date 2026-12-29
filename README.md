# maxillofacial-surgery-exam-best-choice-answers

Board-exam review material for Oral & Maxillofacial Surgery: single-best-answer questions with the correct answers highlighted.

## PDFs

- **OMFS_Board_Review_SBA_Highlighted.pdf**: 162 original single-best-answer questions in 12 sections. Each correct answer is highlighted, with a short explanation and a quick answer key at the end.
- **OMFS_Danger_Zones.pdf**: danger zones in maxillofacial surgery: the facial danger triangle, Seckel's 7 nerve zones, the facial nerve in each approach, orbit, orthognathic, implants, neck and airway, and donor sites. Key distances are highlighted, and there are 15 self-test questions at the end.

These are original questions, not real past papers. They follow the published board blueprints (ABOMS, Saudi Board, Iraqi Board) and the standard textbooks (Hupp 7th ed., Fonseca, Miloro, Neville, Ellis & Zide). Guidelines change, so check against your current textbook.

## Rebuilding the PDFs

Needs Python 3 with `reportlab`, and the DejaVu and Liberation fonts.

```
python3 build_pdf.py OMFS_Board_Review_SBA_Highlighted.pdf
python3 danger_zones.py OMFS_Danger_Zones.pdf
```

The questions are in `questions.py` (board review) and `danger_zones.py` (danger zones).
