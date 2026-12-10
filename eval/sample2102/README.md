# 표본 2,102문항 채점 자료

Korean Jev Decision Index v0.2에서 추출한 표본 2,102문항으로 범용 대형 모델 3개와 이 모델을 비교한 자료입니다. 측정일은 2026-12-10입니다.

## 파일

- `sample_ids.json`: 표본 문항 ID입니다. 시험 단위마다 몇 문항을 뽑았는지(plan)와 단위별 ID 목록(strata)이 들어 있습니다. seed는 142입니다.
- `sample_scores.json`: 모델 20개의 표본 점수, 영역 5개 점수, 단위별 점수입니다. 전체 82,452문항 점수가 있는 모델은 함께 적었습니다.
- `rescore_sample.py`: 표본으로 다시 채점하는 코드입니다.

## 표본 점수

| 모델 | 표본 지수 | 전체 82,452문항 지수 |
|---|---:|---:|
| Claude Fable 5.2 (thinking: high) | 82.68 | 측정하지 않음 |
| Claude Opus 5.5 (thinking: high) | 82.38 | 측정하지 않음 |
| GPT-6 Astra (reasoning: high) | 80.71 | 측정하지 않음 |
| hdatf-Decision-4B-ko-v1 (이 모델) | 72.53 | 72.02 |
| Jev 1.14 (TypeSafe API) | 68.02 | 67.75 |

## 다시 채점하기

시험 저장소에서 `score.py`와 `data/`를 받은 뒤, 해당 폴더에서 아래 명령을 실행합니다.

```bash
python <이 폴더>/rescore_sample.py <이 폴더>/sample_ids.json <이 저장소>/eval/predictions/topft_adjudex_212223_mixavg_t26w.jsonl.gz
```

코드는 정답 줄과 예측을 표본 ID로 필터링합니다. NOLLI 퍼즐과 FunctionChat 대화 묶음은 전체가 표본에 포함된 경우만 남기며, 일부만 포함되면 중단합니다. 이후 공식 `score.py`의 `expanded_index_score`로 채점합니다.

이 저장소의 예측 파일로 다시 채점한 결과(2026-12-10), 이 모델은 72.5347, newsbang/adjudex-4b-v7은 66.9510, nari-decision-9b는 64.4965를 기록해 `sample_scores.json`의 값과 같았습니다.

## 한계

- 표본 값입니다. 공개 모델 16개와 Jev 1.14를 포함한 모델 17개에서 표본 점수와 전체 점수의 차이는 평균 0.94, 최대 2.17입니다.
- Claude Fable 5.2, Claude Opus 5.5, GPT-6 Astra는 API로 호출한 범용 대형 모델입니다. 10문항씩 묶어 질문하고, 보기별 확률을 JSON으로 받았습니다. 세 모델의 답안 파일은 Jev 1.14와 같은 방침으로 공개하지 않습니다.
- Claude Fable 5.2는 응답 선호 10문항에서 API 안전 장치가 요청을 거절해 답을 받지 못했습니다. 공식 채점 방식에 따라 오답으로 처리했습니다. 2,102문항 중 2,092문항에 응답했습니다.
- GPT-6 Astra는 codex CLI로 호출했으며, system 글을 입력 앞에 붙였습니다.
- 이 시험에는 공식 순위표가 없습니다(`official_jev_index=False`).
