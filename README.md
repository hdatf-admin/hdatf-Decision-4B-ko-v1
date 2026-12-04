<p align="center"><img src="assets/hero.svg" width="100%" alt="HDATF Decision-4B-ko-v1"></p>

<p align="center">
<a href="https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1"><img src="https://img.shields.io/badge/HDATF-Decision--4B--ko--v1-1C5CAB?style=for-the-badge" alt="HDATF"></a>
<img src="https://img.shields.io/badge/Korean_Jev_Decision_Index-72.02-0A2A55?style=for-the-badge" alt="72.02">
<a href="https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1"><img src="https://img.shields.io/badge/Hugging_Face-weights-2A78D6?style=for-the-badge" alt="Hugging Face"></a>
<img src="https://img.shields.io/badge/License-Apache_2.0-6E7784?style=for-the-badge" alt="Apache 2.0">
</p>

# hdatf-Decision-4B-ko-v1

가중치(약 8.4GB)는 Hugging Face 저장소에 있습니다: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
이 저장소에는 모델 카드, 사용 예제, 예측 파일과 채점 결과, 라이선스 고지가 있습니다.

한국어 판단에 맞춰 학습한 4B 결정 모델입니다.
글이나 그림(최대 4장)으로 상황을 주고 보기를 제시하면, 보기마다 확률을 냅니다.
글을 만들어 내지 않고 보기 중에서 고르기만 합니다.

A 4B decision model tuned for Korean. Given a situation (text, up to 4 images) and options, it returns a probability for each option.
It scored 72.02 on the Korean Jev Decision Index v0.2 (82,452 items, official `score.py`, self-measured), the highest among the 10 Korean public decision models we measured under the same conditions.

## English summary

- **What it is**: a Korean decision model (choice, yes/no, rating) by HDATF. It does not generate text; it returns one probability per option, so it fits routing, triage, grading, moderation and LLM-as-a-judge style checks in Korean.
- **Input**: a situation as text and up to 4 images (PNG, JPEG, WEBP), plus a question of type `choice` (up to 255 options), `noul` (yes/no) or `score` (2 to 10 levels).
- **Result**: 72.02 on the Korean Jev Decision Index v0.2. Paired cluster bootstrap on the pre-temperature version (70.60, same argmax): +4.39 over its base model Adjudex-4B v7 (95% interval +3.40 to +5.44) and +6.71 over the next Korean model nari-decision-9b (95% interval +5.51 to +7.83).
- **English kept**: 192 vs 192 on the 231 public JevBench items, -0.76 points on a 656-item English policy dev set, against the base model.
- **Known weaknesses**: toxicity rating (RTP-LX) accuracy fell from 44.4 to 39.0; KMMLU accuracy fell from 59.7 to 59.2; image judgment has not been scored on a Korean benchmark yet.
- **Use cases**: reranking embedding-search candidates, RAG answerability checks, ontology relation choice and wiki duplicate detection. The retrieval area (MIRACL Korean) of the Korean benchmark rose from 56.74 (base) to 67.92. See `examples/rerank.py`.
- **Reproduce**: predictions of all 14 compared models (item ids and probabilities only) and official `score.py` outputs are in https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1 under `eval/`.
- **How**: Adjudex-4B v7 (Qwen3.5-4B base) + three LoRA rank-16 runs (seeds 21, 22, 23) on Korean decision data, averaged and merged; probability temperature 2.5324. Serve it with the original code in `source/src/autojev`.
- **License**: Apache 2.0 with the base model NOTICE. Training data licenses are listed below; no training text is included in this repository.

## 한국어 결정 시험 점수

<p align="center"><img src="assets/scoreboard.svg" width="100%" alt="HDATF scoreboard"></p>

시험은 Korean Jev Decision Index v0.2입니다.  
문항은 82,452개이며, 시험 저장소의 공식 `score.py`로 채점했습니다.

| 모델 | 저장소 | 점수 |
|---|---|---|
| **hdatf-Decision-4B-ko-v1 (이 모델)** | - | **72.02** |
| Adjudex-4B v7 (출발 모델) | newsbang/adjudex-4b-v7 | 66.21 |
| nari-decision-9b | blackmallangcow/nari-decision-9b | 63.89 |
| nari-decision-4b | blackmallangcow/nari-decision-4b | 62.68 |
| Torchcast Decision 4B | torchcast-ai/torchcast-decision-4b | 61.67 |
| Xevn-4B | quevirus/Xevn-4B | 61.50 |
| kd-4b-ko-v0 | ThakiCloud/kd-4b-ko-v0 | 58.65 |
| K-Decision-9B-v2 | ONYULTEA/K-Decision-9B-v2 | 57.70 |
| Kanana decide 3B | kakaocorp/kanana-2-v-decide-3b-2611 | 57.64 |
| CoCo-Decision-4B-Ko | corners-ai/CoCo-Decision-4B-Ko | 57.23 |
| CoCo-Decision-2.4-4B | corners-ai/CoCo-Decision-2.4-4B | 57.17 |
| Qwen3.5-4B (바탕 모델, 글자 읽기) | Qwen/Qwen3.5-4B | 51.92 |
| kojev-4b | yblee-dacon/kojev-4b | 50.16 |
| KoJev-v0 | NomaDamas/KoJev-v0 | 1.35 |

### 점수 차이의 95% 구간

짝지은 cluster bootstrap을 1,000번 수행해 구간을 측정했습니다.  
온도를 맞추기 전 점수(70.60)를 기준으로 측정했습니다.  
온도는 선택하는 답을 바꾸지 않으므로, 이 점수와 공개 점수의 정답 여부는 문항별로 같습니다.

- 출발 모델 Adjudex-4B v7보다 +4.39점이며, 구간은 [+3.40, +5.44]입니다.
- nari-decision-9b보다 +6.71점이며, 구간은 [+5.51, +7.83]입니다.
- nari-decision-4b보다 +7.92점이며, 구간은 [+6.68, +9.13]입니다.
- Xevn-4B보다 +9.10점이며, 구간은 [+7.97, +10.25]입니다.
- 측정한 국내 모델 9개와의 구간은 모두 0보다 큽니다(K-Decision-9B-v2는 구간을 측정하지 않았습니다).

### 측정 조건과 한계

- 모든 점수는 저희 GPU에서 저희가 측정한 값입니다. 제3자가 측정한 값은 없습니다.
- 이 시험에는 공식 순위표가 없습니다. `score.py`에는 `official_jev_index=False`로 적혀 있습니다. 그래서 "공식 1위"라고 하지 않습니다.
- 경쟁 모델은 원래 저장소의 코드를 판(revision)을 고정해 그대로 사용했습니다.
- 입력 형태가 두 가지로 읽히면 두 형태로 모두 풀고, 높은 값을 경쟁 모델의 점수로 했습니다.
- K-Decision-9B-v2는 저장소의 서빙 형태로 측정한 값입니다. 다른 입력 형태로는 풀지 않았습니다. 그 형태로 받을 수 있는 최대값도 62.87이라 순위는 바뀌지 않습니다.
- 출발 모델을 Adjudex-4B v7로 고른 것은 이 시험의 원본 점수를 확인한 뒤입니다.
- 모든 모델의 예측 파일(문항 ID와 보기별 확률만 포함)과 채점 결과를 https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1 의 `eval` 폴더에 공개했습니다. 누구나 공식 `score.py`로 다시 채점할 수 있습니다.
- 학습 자료의 42%는 시험과 같은 출처(KoBEST, SQuARe, MIRACL)의 공식 학습용 자료입니다. 시험 문항 자체는 사용하지 않았습니다.

## 영어 유지

한국어로 학습하면서 영어 판단이 떨어지지 않았는지 측정했습니다.
모두 출발 모델 Adjudex-4B v7과 비교한 값입니다.

- 개발용 영어 정책 판단 656문항: -0.76%p.
- JevBench 공개 231문항: 192 대 192(같음).
- DecisionPivot 핵심: 42.1 대 41.8.

영어 성능은 "올랐다"가 아니라 "유지했다"로 읽어 주십시오.

## 알려진 약점

- 독성 정도 판단(RTP-LX)의 정확도가 44.4에서 39.0으로 하락했습니다.
- 같은 과제의 RPS 기술 점수는 출발 모델이 33.76, 온도를 맞추기 전 모델이 0.0, 공개 판이 27.51입니다.
- 온도(2.5324)는 개발용 독성 자료(BEEP, 시험과 다른 출처)로 선정했습니다. 다만 이 작업은 시험의 RTP-LX 값 0.0을 확인한 뒤 시작했습니다.
- KMMLU 정확도는 59.7에서 59.2로 0.5 하락했습니다.
- 그림 입력에는 출발 모델의 그림 인코더를 그대로 사용합니다(텐서 297개 해시 일치). 그림 판단의 한국어 시험 점수는 아직 측정하지 않았습니다.

## 쓰임새: 데이터 온톨로지, 위키, 임베딩 검색

이 모델은 보기 가운데 하나를 고르고 확률을 내기 때문에 지식 관리 작업에도 그대로 쓸 수 있습니다.

- 임베딩 검색 결과 다시 고르기: 벡터 검색이나 BM25가 뽑은 후보 문서를 보기로 넣으면, 질문에 가장 잘 답하는 문서에 높은 확률을 줍니다.
- 답할 수 있는 문서인지 거르기: RAG에서 답을 만들기 전에 찾은 문서만으로 답할 수 있는지 예와 아니오로 묻습니다.
- 온톨로지 관계 고르기: 두 개체 사이의 관계(부분, 같음, 종류, 없음 같은 관계 보기)를 고릅니다.
- 위키 중복 문서 찾기: 두 문서가 같은 대상을 설명하는지 예와 아니오로 묻습니다.

근거: 한국어 결정 시험의 검색 영역(MIRACL 한국어) 점수가 출발 모델 56.74에서 67.92로 11.18 올랐습니다.

아래는 공장 설비 예시 문장 7개를 이 모델에 직접 물어 받은 확률입니다. 시험 문항이 아니라 직접 만든 예시이며, 2026-12-04에 B200 1/7 조각에서 측정했습니다(판정 한 번에 77ms에서 319ms가 걸렸습니다).

| 쓰임새 | 물은 것 | 모델이 고른 답 |
|---|---|---|
| 검색 결과 다시 고르기 | "압출기 온도가 기준보다 높을 때 어떻게 해야 하나요?"에 맞는 문서(후보 4개) | 온도 이상 대응 문서 0.932, 정기 점검 0.029, 센서 교체 0.022, 사출기 금형 온도 0.016 |
| 답할 수 있는 문서인지 | 온도 이상 대응 문서로 답할 수 있나 | 예 0.860 |
| 답할 수 있는 문서인지 | 사출기 금형 온도 문서로 답할 수 있나 | 아니오 0.935 |
| 온톨로지 관계 | 'TT-301'(배럴에 붙은 온도 센서)과 '압출기 3호기' | 부분 0.771 |
| 온톨로지 관계 | '압출기 3호기'와 '단축 압출기' | 종류 0.778 |
| 위키 중복 문서 | '압출기 3호기' 문서와 'EXT-03' 문서(같은 설비) | 예 0.904 |
| 위키 중복 문서 | '압출기 3호기' 문서와 '사출기 5호기' 문서 | 아니오 0.947 |

검색 결과 재선택과 답변 가능한 문서 필터링을 `examples/rerank.py`에 함수로 구현했습니다.

## 학습 방법

- 출발 모델은 Adjudex-4B v7(newsbang/adjudex-4b-v7, 판 ff4677a2, Apache 2.0)입니다. 바탕 모델은 Qwen3.5-4B(판 851bf6e8)입니다.
- LoRA rank 16으로 seed 21, 22, 23을 각각 학습했습니다.
- seed마다 20,000건으로 5,000 step을 학습했습니다. 길이 한도는 3,072이고 학습률은 5e-5입니다.
- 손실 함수는 보기 logits의 cross-entropy입니다. 판정 머리(readout)는 학습하지 않았습니다.
- 세 LoRA의 가중치 변화를 평균해 본체에 합쳤습니다.
- 이 조합은 시험 결과를 확인하기 전에 개발용 규칙에 따라 선택했습니다.
- 확률 온도는 출시 값 0.974의 2.6배인 2.5324입니다. 가장 높은 보기를 고르는 답은 온도와 관계없습니다.

## 학습 자료와 라이선스

| 자료 | 배합 | 라이선스 |
|---|---|---|
| KoBEST 공식 학습용 | 22% | CC BY-SA 4.0 |
| SQuARe 공식 학습용 | 14% | MIT (Copyright 2023-present NAVER Cloud Corp.) |
| MIRACL 한국어 학습용 | 6% | 주석 Apache 2.0, 위키백과 글 CC BY-SA 3.0 |
| KorQuAD 1.0 학습용 | 12% | CC BY-ND 2.0 KR |
| 영어 정책 판단 합성 문항 | 10% | 합성 문항(남의 글 없음) |
| KLUE NLI, MRC, RE, DST, TC, STS | 31% | CC BY-SA 4.0 |
| NSMC | 5% | GitHub 표기 CC0 1.0, Hub 표기 CC BY 2.0 |

- 지시문과 보기 이름을 새로 작성했습니다.
- 시험과 유사한 문항을 추가로 제외했습니다(KoBEST 240개, SQuARe 62개, MIRACL 202개, KorQuAD 89개).
- 시험 문항, 표현만 바꾼 문항, KMMLU 학습용 자료, NOLLI, RTP-LX, GSM8K 방식 자료는 사용하지 않았습니다.
- 이 저장소에는 학습 자료의 글이나 문항을 넣지 않았습니다.

## 사용 방법

<p align="center"><img src="assets/decide.svg" width="100%" alt="HDATF decision scenes"></p>

출발 모델과 함께 공개된 원본 서버 코드(`source/src/autojev`)를 그대로 사용합니다.

```bash
pip install -r requirements.txt
cd source/src
AUTOJEV_CHECKPOINT=<이 저장소를 받은 폴더> AUTOJEV_HOST=127.0.0.1 PORT=8000 python -m autojev.server
```

요청(`POST /v1/systemone`):

```json
{"model": "jev-latest",
 "state": "주문한 지 일주일이 지났는데 아직 배송 조회가 안 됩니다. 언제 오나요?",
 "questions": {"team": {"type": "choice", "instructions": "이 문의는 어느 부서가 맡아야 합니까?",
                        "criteria": {"배송": null, "환불": null, "제품 불량": null, "회원 정보": null}}},
 "images": []}
```

- 질문 종류는 세 가지입니다. 보기 고르기(`choice`, 보기 최대 255개), 예 또는 아니요(`noul`), 점수 매기기(`score`, 2단계에서 10단계)입니다.
- 한 요청에 그림을 최대 4장까지 넣을 수 있습니다(PNG, JPEG, WEBP, data URL).
- 위 요청에서 이 모델은 "배송"에 확률 0.897을 줬습니다.

## 라이선스와 고지

- 이 모델은 Apache License 2.0으로 배포합니다. `LICENSE`와 `NOTICE`를 함께 제공합니다.
- 출발 모델의 `NOTICE` 원문을 그대로 유지합니다. Qwen, Perplexity, Adjudex를 만든 쪽과 제휴하거나 보증받았다는 뜻은 아닙니다.
- 학습 자료의 라이선스는 위 표와 같습니다. 가중치에 학습 자료의 라이선스가 적용되는지는 원문에서 정하지 않습니다. 이 모델은 글을 생성하지 않고 보기 확률만 출력하므로 학습 자료의 변형물로 보지 않습니다. 이는 저희의 해석이며 법률 의견은 아닙니다.

## 만든 곳

- HDATF(현대에이티에프) LabChin이 만들었습니다.
- 전남테크노파크 GPU 지원 사업의 B200 GPU로 학습하고 평가했습니다.

## 인용 / Citation

```bibtex
@misc{hdatf2026decision4bko,
  title        = {hdatf-Decision-4B-ko-v1: a Korean decision model},
  author       = {{HDATF}},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1}},
  note         = {Code and evaluation files: https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1}
}
```

<p align="center"><img src="assets/footer.svg" width="100%" alt="Built by HDATF"></p>
