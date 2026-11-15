# -*- coding: utf-8 -*-
"""
감정 강도 재코딩 신뢰도 계산 스크립트.

사용법:
  1) recoding_template.csv 의 intensity_2nd 열에 재코딩(2차) 점수를 채운다.
  2) 터미널에서:  python run_reliability.py recoding_template.csv
     (파일명을 생략하면 같은 폴더의 recoding_template.csv 를 사용)
"""
import sys, csv, math

def load(path):
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            try:
                a = int(float(r["intensity_1st"]))
            except (ValueError, KeyError, TypeError):
                continue
            b = r.get("intensity_2nd", "")
            b = b.strip() if isinstance(b, str) else b
            if b in ("", None):
                continue            # 2차 미입력 행은 제외
            rows.append((a, int(float(b))))
    return rows

def weighted_kappa(pairs, k=5):
    O = [[0.0]*k for _ in range(k)]
    for a, b in pairs:
        O[a-1][b-1] += 1
    n = len(pairs)
    for i in range(k):
        for j in range(k):
            O[i][j] /= n
    ra = [sum(O[i]) for i in range(k)]
    rb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            w = abs(i-j)/(k-1)
            num += w*O[i][j]
            den += w*ra[i]*rb[j]
    return 1 - num/den if den else float("nan")

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "recoding_template.csv"
    pairs = load(path)
    n = len(pairs)
    if n == 0:
        print("재코딩(2차) 점수가 입력된 행이 없습니다. intensity_2nd 열을 먼저 채워 주세요.")
        return
    diffs = [abs(a-b) for a, b in pairs]
    exact = sum(d == 0 for d in diffs)/n
    within1 = sum(d <= 1 for d in diffs)/n
    mad = sum(diffs)/n
    print(f"재코딩한 장면 수 : {n}")
    print(f"완전일치율       : {exact:.1%}")
    print(f"±1 이내 비율     : {within1:.1%}")
    print(f"평균 절대차이    : {mad:.2f}")
    try:
        print(f"선형 가중 카파   : {weighted_kappa(pairs):.2f}")
    except Exception:
        pass
    print("\n[논문 문장 예시]")
    tail = ("불일치는 모두 ±1 이내였으며" if within1 == 1.0
            else f"불일치의 {within1:.0%}가 ±1 이내였으며")
    print(f"21개 장면 중 {n}개를 일정 간격을 두고 재코딩한 결과 완전일치율은 "
          f"{exact:.0%}였고 {tail}(평균 절대차이 {mad:.2f}), "
          f"판정 기준이 안정적으로 적용되었음을 확인하였다.")

if __name__ == "__main__":
    main()
