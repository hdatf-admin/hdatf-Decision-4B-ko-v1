# 한국어 결정 시험 예측 파일과 채점 결과

누구나 모델 카드의 점수를 다시 채점할 수 있도록 예측 파일을 공개합니다.  
예측 파일에는 문항 ID, 보기 ID, 보기별 확률만 포함하며, 문항 내용은 넣지 않았습니다.

## 시험

- Korean Jev Decision Index v0.2의 82,452문항입니다.
- 시험 저장소는 Hugging Face의 bzantium/korean-jev-decision-index입니다(commit 4117674593fcf4d015fa81019de3c261e5817177).
- 해당 저장소의 공식 `score.py`로 채점했습니다.

## 표본 2,102문항

표본 2,102문항으로 범용 대형 모델 3개(Claude Fable 5.2, Claude Opus 5.5, GPT-6 Astra)와 비교한 자료는 `sample2102/`에 있습니다.

## 파일

`predictions/<이름>.jsonl.gz`에는 한 줄에 한 문항이 들어 있습니다.  
`scores/<이름>.json`에는 공식 `score.py`가 산출한 결과(전체 점수, 영역 점수, 과제 점수)가 들어 있습니다.

| 파일 이름 | 모델 | 점수 |
|---|---|---|
| topft_adjudex_212223_mixavg_t26w | hdatf-Decision-4B-ko-v1 (이 모델) | 72.02 |
| top_adjudex | newsbang/adjudex-4b-v7 | 66.21 |
| dom_nari9b_auto | blackmallangcow/nari-decision-9b | 63.89 |
| dom_nari4b_keep | blackmallangcow/nari-decision-4b | 62.68 |
| top_torchcast | torchcast-ai/torchcast-decision-4b | 61.67 |
| xevn_4b | quevirus/Xevn-4B | 61.50 |
| dom_kd4b_fp32 | ThakiCloud/kd-4b-ko-v0 | 58.65 |
| kev9b_original | jaredpalmer/kev-9b | 57.95 |
| dom_kdec9b_serve | ONYULTEA/K-Decision-9B-v2 | 57.70 |
| dom_kanana | kakaocorp/kanana-2-v-decide-3b-2611 | 57.64 |
| dom_coco4bko | corners-ai/CoCo-Decision-4B-Ko | 57.23 |
| dom_coco24 | corners-ai/CoCo-Decision-2.4-4B | 57.17 |
| qwen35_4b_zeroshot | Qwen/Qwen3.5-4B | 51.92 |
| dom_kojev4b_keep | yblee-dacon/kojev-4b | 50.16 |
| kev4b_original | jaredpalmer/kev-4b | 49.53 |
| dom_kojevv0_keep | NomaDamas/KoJev-v0 | 1.35 |

- 이름 끝의 `auto`와 `keep`은 두 가지 입력 형태입니다. 모델 저장소 설명에서 두 형태로 해석되는 경우 모두 풀었으며, 이 표에는 높은 쪽을 실었습니다.
- `dom_kdec9b_serve`는 저장소의 서빙 형태로 풀어 얻은 값입니다.
- `kev9b_original`, `kev4b_original`은 원본 가중치로 추가 학습 없이 푼 결과입니다.
- Jev 1.14(67.75)는 API 응답으로 산출한 결과이므로 예측 파일을 포함하지 않았습니다.

## 다시 채점하기

시험 저장소에서 `score.py` 와 `data/` 를 받은 뒤, 해당 폴더에서 아래 명령을 실행합니다.

```python
import gzip, json, sys
sys.argv = ["score.py"]
import score

rows = [json.loads(r["sample"]) for r in score.read_selected("data/test.parquet", "test.parquet")]
cases = {"nolli": [], "dialog": []}
for case in score.read_selected("data/cases.parquet", "cases.parquet"):
    cases[case["component"]].append(json.loads(case["sample"]))
records = [json.loads(line) for line in gzip.open("predictions/topft_adjudex_212223_mixavg_t26w.jsonl.gz", "rt", encoding="utf-8")]
print(score.expanded_index_score(rows, cases, records)["korean_jev_index"])
```

이 저장소의 파일로 다시 채점한 결과, 이 모델은 72.02355610083484, nari-decision-9b는 63.892372238930804로 `scores/`의 값과 같았습니다.

## 한계

- 모든 예측은 저희 GPU에서 저희가 직접 계산했습니다. 제3자가 계산한 값은 없습니다.
- 경쟁 모델은 원래 저장소의 코드를 판(revision)을 고정해 수정 없이 그대로 사용했습니다.
- 이 시험에는 공식 순위표가 없습니다(`official_jev_index=False`).
