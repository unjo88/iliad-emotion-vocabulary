# -*- coding: utf-8 -*-
"""
감정어 사전(표층형)으로 전 24권을 전수 집계하여 권별·범주별 출현 수를 산출한다.

입력 : 행 단위 코퍼스(Book, Line, Text_EN 열)  ※ Lattimore(1951) 원문 행은
        저작권상 비공개이므로 본 저장소에는 포함하지 않는다(연구자 보관).
       data/emotion_lexicon_frequency.xlsx  (표층형별_개별빈도 시트: 공개)
출력 : data/book_category_distribution.csv  (권 x 범주 출현 수)

집계 규칙 : 각 표층형을 단어경계 기준 정확 일치(대소문자 무시)로 집계하고,
            표제어의 대분류(감정 범주)로 합산한다. (논문 2.3절·<표 4>와 동일)

사용법 : python code/build_frequency.py <corpus.xlsx> [lexicon.xlsx]
"""
import sys, re, csv, collections
import openpyxl

CATS = ['분노', '슬픔', '두려움', '애정', '기쁨', '애도·통곡', '울음·눈물',
        '증오·혐오', '연민', '수치', '갈망', '고통', '절망·비참', '거부', '모욕']


def load_lexicon(path):
    ws = openpyxl.load_workbook(path, read_only=True)['표층형별_개별빈도']
    form2cat = {}
    for head, cat, form, freq in list(ws.iter_rows(min_row=2, values_only=True)):
        if form:
            form2cat.setdefault(form.strip().lower(), cat)
    return form2cat


def main():
    corpus = sys.argv[1]
    lex = sys.argv[2] if len(sys.argv) > 2 else "data/emotion_lexicon_frequency.xlsx"
    form2cat = load_lexicon(lex)
    pats = {f: re.compile(r'\b' + re.escape(f) + r'\b', re.I) for f in form2cat}

    ws = openpyxl.load_workbook(corpus, read_only=True).worksheets[0]
    book_cat = collections.defaultdict(collections.Counter)
    for r in ws.iter_rows(min_row=2, values_only=True):
        book, text = r[0], (r[3] or "")
        if not text:
            continue
        for f, pat in pats.items():
            n = len(pat.findall(text))
            if n:
                book_cat[book][form2cat[f]] += n

    with open("data/book_category_distribution.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["book"] + CATS + ["book_total"])
        colsum = collections.Counter()
        for b in range(1, 25):
            row = [book_cat[b][c] for c in CATS]
            for c, v in zip(CATS, row):
                colsum[c] += v
            w.writerow([b] + row + [sum(row)])
        w.writerow(["total"] + [colsum[c] for c in CATS] + [sum(colsum.values())])
    print("data/book_category_distribution.csv 생성 (총", sum(colsum.values()), "회)")


if __name__ == "__main__":
    main()
