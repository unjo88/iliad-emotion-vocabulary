# -*- coding: utf-8 -*-
"""
권별 감정 범주 분포의 비지도 계층적 군집분석 + 덴드로그램.

입력 : data/book_category_distribution.csv  (권별 x 감정범주 출현 수, 공개 파생 수치)
방법 : 권별 범주 '출현 비율' 벡터를 각 범주 기준으로 표준화(z-score) 후
       유클리드 거리 + Ward 연결법으로 계층적 군집분석.
출력 : 콘솔(군집 구성, 조합 안정성) + figures/Figure_dendrogram.png

사용법:  python code/run_clustering.py data/book_category_distribution.csv
         (파일명을 생략하면 같은 경로의 기본 CSV를 사용)

* 원문 행(Lattimore 1951)은 저작권상 비공개이며, 본 스크립트는 공개된
  파생 수치(권별 범주 빈도)만으로 군집 결과를 재현한다.
"""
import sys, csv
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
from scipy.spatial.distance import pdist


def load(path):
    rows = list(csv.reader(open(path, encoding="utf-8-sig")))
    cats = rows[0][1:-1]
    books, M = [], []
    for r in rows[1:]:
        if r and r[0].isdigit():
            books.append(int(r[0]))
            M.append([float(x) for x in r[1:-1]])
    return books, cats, np.array(M)


def standardize(M):
    P = M / M.sum(axis=1, keepdims=True)          # 권별 범주 비율
    return (P - P.mean(0)) / (P.std(0) + 1e-9)     # 범주별 z-score


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/book_category_distribution.csv"
    books, cats, M = load(path)
    Xs = standardize(M)

    Z = linkage(Xs, method="ward", metric="euclidean")
    print("[Ward · 유클리드] 군집 구성")
    for k in (2, 3, 4):
        lab = fcluster(Z, k, criterion="maxclust")
        groups = {}
        for b, l in zip(books, lab):
            groups.setdefault(int(l), []).append(b)
        print(f"  k={k}: " + " | ".join("C%d=%s" % (c, groups[c]) for c in sorted(groups)))

    late = set([18, 19, 22, 23, 24])
    print("\n[조합 안정성] 24권이 속한 2-군집이 {18,19,22,23,24}를 포함하는가")
    for method, metric in [("ward", "euclidean"), ("complete", "euclidean"),
                           ("average", "euclidean"), ("average", "cosine"),
                           ("average", "correlation")]:
        Zc = linkage(pdist(Xs, metric=metric), method=method)
        lab = fcluster(Zc, 2, criterion="maxclust")
        c = lab[books.index(24)]
        members = set(b for b, l in zip(books, lab) if l == c)
        print(f"  {method:8s}/{metric:11s}: {'포함' if late <= members else '불포함'} "
              f"(군집 크기 {len(members)})")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.figure(figsize=(9, 4))
        dendrogram(Z, labels=[str(b) for b in books])
        plt.title("Hierarchical clustering of 24 books "
                  "(Ward, Euclidean, standardized category proportions)")
        plt.xlabel("Book"); plt.ylabel("Distance"); plt.tight_layout()
        plt.savefig("figures/Figure_dendrogram.png", dpi=200)
        print("\nfigures/Figure_dendrogram.png 저장 완료")
    except Exception as e:
        print("덴드로그램 생략:", e)


if __name__ == "__main__":
    main()
