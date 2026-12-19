# 일리아스 감정어휘 기반 상향식 서사 분석 (Iliad Emotion-Vocabulary Analysis)

논문 **「감정어휘 기반 상향식 서사 분석 모형: 호메로스 『일리아스』를 중심으로 한 디지털인문학적 접근」**(『국제문화연구』 투고)의 공개 자료 저장소입니다. 감정어 사전·파생 수치·시각화 원본·분석 코드를 공개하여 분석의 재현성을 높입니다.

> **저작권 유의**: Richmond Lattimore 영역본(Univ. of Chicago Press, 1951)의 **원문 행은 저작권상 비공개**입니다. 본 저장소는 빈도·연관강도 등 **파생 수치와 그림만** 공유합니다.

---

## 코퍼스 분석 절차 (7단계)

![코퍼스 분석 절차 7단계](figures/corpus_analysis_7steps.png)

| 단계 | 내용 | 산출 |
|:--:|---|---|
| **1. 코퍼스 구축** | Lattimore 영역본 전 24권을 행 단위로 정리 | 15,869행 코퍼스 |
| **2. 감정어 사전** | 감정 표제어 32개와 포함 표층형·제외 규칙 정의 | 감정어 사전 |
| **3. 빈도 전수조사** | 표층형을 단어경계 정확 일치로 집계 | 표제어·범주별 빈도(총 1,752회) |
| **4. 권별 분포** | 권마다 감정 범주 비중 계산 | 권별 분포·히트맵 |
| **5. 공기·연관강도** | 감정어–인물 공기 집계, PMI·LogDice로 보정 | 공기 네트워크·연관강도 |
| **6. 핵심 장면 코딩** | 21개 핵심 장면의 감정 단계·강도(1~5) 코딩 | 장면별 감정 구조 |
| **7. 종합·시각화** | 결과 종합·해석, Python으로 그림 생성 | 대응 모형·시각화 |

> 한 줄 요약: **텍스트 정리 → 감정어 사전 → 빈도 집계 → 권별 분포 → 공기·연관강도 → 핵심 장면 코딩 → 종합·시각화**

---

## 저장소 구성

```
iliad-emotion-vocabulary/
├─ data/      파생 수치 데이터
│   ├─ emotion_lexicon_frequency.xlsx            감정어 사전 표층형 전수 재검색(Δ=0, 총 1,752회)
│   ├─ book_category_distribution.csv            권(1~24) × 감정범주 출현 수(<표 4> 합계 재현)
│   ├─ association_strength_pairs.csv            주요 감정어–인물 공기쌍 연관강도(<부록 표 1>)
│   ├─ intensity_recoding_result.xlsx            핵심 장면 강도 재코딩 결과(1차·2차·일치지표)
│   ├─ intensity_recoding_worksheet_template.xlsx 재코딩 워크시트(빈 양식)
│   └─ recoding_template.csv                     재코딩 입력용 CSV
├─ docs/      방법 문서
│   └─ intensity_recoding_reliability.md         강도 코딩 신뢰도(동일 연구자 재코딩) 절차
├─ code/      분석 코드
│   ├─ build_frequency.py                        권별·범주별 빈도 집계(코퍼스 → 파생 수치)
│   ├─ run_clustering.py                         권별 분포 군집분석·덴드로그램·조합 안정성
│   └─ run_reliability.py                        재코딩 일치도 지표 산출 스크립트
└─ figures/   시각화 원본(PNG·SVG)
    ├─ Figure1_frequency.*      감정 범주별 출현 빈도
    ├─ Figure2_heatmap.*        권별 감정 분포 히트맵
    ├─ Figure3_model.*          감정 변화–전쟁 서사 대응 모형
    ├─ Figure4_network.*        감정어–인물 공기어 네트워크
    ├─ Figure_dendrogram.png    권별 분포 계층적 군집 덴드로그램
    └─ corpus_analysis_7steps.* 분석 절차 7단계 흐름도
```

## 주요 결과(요약)

- 감정어휘: **32개 표제어 · 총 1,752회**(전 표제어 전수 재검색 Δ=0로 재현 확인).
- 감정 범주: 분노 24.7%로 최다, 슬픔·두려움·애정이 뒤를 이음.
- 권별 군집: **제18·19·22·23·24권**이 애도·슬픔 중심의 후반부 군집을 이루며, 연결법·거리 조합을 바꾸어도 일관되게 유지됨(설정한 4국면은 연속된 권 블록으로 재현되지 않음).
- 핵심 장면 21개: 거절 단계 42.9%로 최다.
- 강도 코딩 재현성: 동일 연구자 재코딩 **완전일치율 76.2%, 불일치 모두 ±1 이내(평균 절대차이 0.24, 선형 가중 카파 0.66)**.

## 재현 방법

**(1) 권별·범주별 빈도 집계** — 원문 행 코퍼스(비공개)에서 파생 수치 생성
```bash
python code/build_frequency.py <corpus.xlsx> data/emotion_lexicon_frequency.xlsx
```

**(2) 권별 분포 군집분석·덴드로그램·조합 안정성** — 공개 파생 수치만으로 재현
```bash
python code/run_clustering.py data/book_category_distribution.csv
```

**(3) 강도 재코딩 신뢰도**
```bash
python code/run_reliability.py data/recoding_template.csv
```
`recoding_template.csv`의 `intensity_2nd` 열에 2차 강도를 입력한 뒤 실행하면 완전일치율·±1 이내 비율·평균 절대차이·선형 가중 카파가 출력됩니다. 자세한 절차는 `docs/intensity_recoding_reliability.md` 참조.

> 연관강도(PMI·nPMI·LogDice)의 공기 집계는 원문 행을 입력으로 하므로, 공개본에는 산출 **결과값**(`association_strength_pairs.csv`)만 수록합니다. `association_strength_pairs.csv`에는 각 요소의 출현 행 수(`emotion_lines`·`character_lines`), 동일 행 공기 수(`raw_cooccurrence`), 전체 행 수(`total_lines` = 15,869)를 함께 수록하여 외부에서 바로 검산할 수 있도록 하였습니다.

> **산식(reproducible formulas)**: 전체 행 수 `N = 15,869`를 기준으로 동일 행(line) 공기를 세어 다음과 같이 산출한다(로그의 밑은 2). `PMI = log₂(c·N / (f_x·f_y))`, `nPMI = PMI / (−log₂(c/N))`, `LogDice = 14 + log₂(2c / (f_x + f_y))` (c = 공기 행 수, f_x·f_y = 각 요소의 출현 행 수). 예: `anger`(f_x = 225) – `Zeus`(f_y = 523), 공기 c = 16 → `PMI = log₂(16·15869 / (225·523)) ≈ 1.11`.

> **인물 식별 기준(character identification)**: 공기 집계에서 인물은 **모두 고유명 정확 일치**(exact name match)로 식별한다(예: `Agamemnon`은 부칭 Atreides 등을 포함하지 않는다). 이 기준에서 `association_strength_pairs.csv`의 11개 쌍은 공개 데이터만으로 재현된다.

## 인용 (Citation)

> 정운조(鄭雲操). 감정어휘 기반 상향식 서사 분석 모형: 호메로스 『일리아스』를 중심으로 한 디지털인문학적 접근. 『국제문화연구』.

## 라이선스

- 코드(`code/`): **MIT License**
- 데이터·문서·그림(`data/`, `docs/`, `figures/`): **CC BY 4.0**
- Lattimore 번역 원문 행: 저작권상 비공개(본 저장소 미포함)
