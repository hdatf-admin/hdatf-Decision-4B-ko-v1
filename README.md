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

**한국어 판단 능력에 최적화된 4B 결정 모델(Decision Model)**

hdatf-Decision-4B-ko-v1은 한국어 환경에서의 판단 및 의사결정 능력을 강화한 4B 규모의 모델입니다.

텍스트와 이미지(최대 4장)로 구성된 상황과 선택지를 입력받아 각 선택지에 대한 확률을 반환합니다. 일반적인 생성형 언어 모델과 달리 자유 형식의 텍스트를 생성하지 않으며, 주어진 선택지에 대한 판단을 확률 분포로 제공합니다.

Korean Jev Decision Index v0.2에서 **72.02점**을 기록했으며, 동일한 평가 환경에서 자체 측정한 국내 공개 결정 모델 10종의 점수를 모두 상회했습니다.

## Overview

hdatf-Decision-4B-ko-v1 is a 4B decision model optimized for Korean-language decision-making tasks. Given a situation described through text and up to four images, along with a set of options, the model returns a probability distribution over the provided options rather than generating free-form text.

The model achieved a score of **72.02** on the Korean Jev Decision Index v0.2, evaluated on 82,452 items using the benchmark repository's official `score.py` script. This is the highest score among the Korean public decision models included in our in-house evaluation under the same conditions.

All reported results are self-evaluated and do not represent an official leaderboard or independent third-party evaluation.

### Key facts

- **What it is**: a Korean decision model (choice, yes/no, rating) by HDATF. It does not generate text; it returns one probability per option, so it fits routing, triage, grading, moderation and LLM-as-a-judge style checks in Korean.
- **Input**: a situation as text and up to 4 images (PNG, JPEG, WEBP), plus a question of type `choice` (up to 255 options), `noul` (yes/no) or `score` (2 to 10 levels).
- **Result**: 72.02 on the Korean Jev Decision Index v0.2. Paired cluster bootstrap on the pre-temperature version (70.60, same argmax): +4.39 over its base model Adjudex-4B v7 (95% interval +3.40 to +5.44) and +6.71 over the next Korean model nari-decision-9b (95% interval +5.51 to +7.83).
- **English kept**: 192 vs 192 on the 231 public JevBench items, -0.76 points on a 656-item English policy dev set, against the base model.
- **Known weaknesses**: toxicity rating (RTP-LX) accuracy fell from 44.4 to 39.0; KMMLU accuracy fell from 59.7 to 59.2; image judgment has not been scored on a Korean benchmark yet.
- **Use cases**: reranking embedding-search candidates, RAG answerability checks, ontology relation choice and wiki duplicate detection. The retrieval area (MIRACL Korean) of the Korean benchmark rose from 56.74 (base) to 67.92. See `examples/rerank.py`.
- **Reproduce**: predictions of all 14 compared models (item ids and probabilities only) and official `score.py` outputs are in https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1 under `eval/`.
- **How**: Adjudex-4B v7 (Qwen3.5-4B base) + three LoRA rank-16 runs (seeds 21, 22, 23) on Korean decision data, averaged and merged; probability temperature 2.5324. Serve it with the original code in `source/src/autojev`.
- **License**: Apache 2.0 with the base model NOTICE. Training data licenses are listed below; no training text is included in this repository.

## 1. 한국어 판단 성능 (Benchmark)

<p align="center"><img src="assets/scoreboard.svg" width="100%" alt="HDATF scoreboard"></p>

- **벤치마크:** Korean Jev Decision Index v0.2
- **평가 문항 수:** 82,452개
- **평가 방식:** 벤치마크 저장소에서 제공하는 공식 `score.py` 사용
- **평가 주체:** HDATF LabChin

| 모델 | 모델 저장소 | 점수 |
|---|---|---:|
| **hdatf-Decision-4B-ko-v1 (Ours)** | — | **72.02** |
| Adjudex-4B v7 (Starting Model) | newsbang/adjudex-4b-v7 | 66.21 |
| nari-decision-9b | blackmallangcow/nari-decision-9b | 63.89 |
| nari-decision-4b | blackmallangcow/nari-decision-4b | 62.68 |
| Torchcast Decision 4B | torchcast-ai/torchcast-decision-4b | 61.67 |
| Xevn-4B | quevirus/Xevn-4B | 61.50 |
| kd-4b-ko-v0 | ThakiCloud/kd-4b-ko-v0 | 58.65 |
| K-Decision-9B-v2 | ONYULTEA/K-Decision-9B-v2 | 57.70 |
| Kanana decide 3B | kakaocorp/kanana-2-v-decide-3b-2611 | 57.64 |
| CoCo-Decision-4B-Ko | corners-ai/CoCo-Decision-4B-Ko | 57.23 |
| CoCo-Decision-2.4-4B | corners-ai/CoCo-Decision-2.4-4B | 57.17 |
| Qwen3.5-4B (Base Model, 텍스트 기반 평가) | Qwen/Qwen3.5-4B | 51.92 |
| kojev-4b | yblee-dacon/kojev-4b | 50.16 |
| KoJev-v0 | NomaDamas/KoJev-v0 | 1.35 |

### 통계적 유의성

모델 간 성능 차이의 통계적 유의성을 확인하기 위해 대응표본 군집 부트스트랩(paired cluster bootstrap)을 1,000회 수행하고, 95% 신뢰구간을 산출했습니다.

통계 분석에는 온도 보정 이전 점수인 **70.60점**을 사용했습니다. 온도 보정은 최상위 선택지(argmax)를 변경하지 않으므로, 보정 전후 모델의 문항별 정답 여부는 동일합니다.

| 비교 모델 | 점수 차이 | 95% 신뢰구간 |
|---|---:|---:|
| Adjudex-4B v7 | +4.39 | [+3.40, +5.44] |
| nari-decision-9b | +6.71 | [+5.51, +7.83] |
| nari-decision-4b | +7.92 | [+6.68, +9.13] |
| Xevn-4B | +9.10 | [+7.97, +10.25] |

신뢰구간을 산출한 국내 비교 모델 9종 모두에서 성능 차이의 95% 신뢰구간 하한이 0을 초과했습니다. K-Decision-9B-v2에 대해서는 별도의 신뢰구간을 산출하지 않았습니다.

### 평가 조건 및 한계

평가 결과의 투명성과 재현성을 확보하기 위해 다음 사항을 명시합니다.

- 모든 평가 결과는 자체 GPU 환경에서 측정했으며, 독립적인 제3자 검증을 거치지 않았습니다.
- 해당 벤치마크에는 공식 리더보드가 존재하지 않습니다. 평가 스크립트에도 `official_jev_index=False`로 명시되어 있으므로, 본 결과를 공식 순위 또는 공식 1위로 주장하지 않습니다.
- 비교 모델은 각 원본 저장소의 리비전(revision)을 고정하고, 제공된 코드를 그대로 사용해 평가했습니다.
- 두 가지 입력 형식으로 해석할 수 있는 경우에는 각각 평가한 뒤 더 높은 점수를 비교 결과로 채택했습니다.
- K-Decision-9B-v2는 원본 저장소에서 제공하는 서빙 형식으로 평가했으며, 대체 입력 형식은 평가하지 않았습니다. 해당 형식에서 산출 가능한 점수의 상한은 62.87점으로, 본 모델과의 순위 관계에는 영향을 미치지 않습니다.
- 학습 시작 모델인 Adjudex-4B v7은 해당 벤치마크에서의 기존 성능을 확인한 후 선정했습니다.
- 전체 학습 데이터의 42%는 평가 벤치마크와 동일한 데이터 출처(KoBEST, SQuARe, MIRACL)의 공식 학습용 분할(train split)에서 구성했습니다. 평가 문항 자체는 학습에 사용하지 않았습니다.

### 평가 결과의 재현성

모델별 예측 결과와 채점 결과를 아래 GitHub 저장소의 `eval/` 디렉터리에 공개합니다.

https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1

예측 파일에는 문항 ID와 선택지별 확률만 포함되어 있으며, 벤치마크에서 제공하는 공식 `score.py`를 사용해 평가 결과를 재현할 수 있습니다.

## 2. 영어 판단 성능 유지 (English Capability Retention)

한국어 특화 학습 과정에서 기존 모델의 영어 판단 능력이 저하되는지를 확인하기 위해 별도의 영어 평가를 수행했습니다.

모든 비교는 학습 시작 모델인 Adjudex-4B v7을 기준으로 합니다.

| 평가 항목 | 평가 결과 |
|---|---|
| 영어 정책 판단 개발 데이터셋 (656문항) | -0.76%p |
| JevBench 공개 데이터셋 (231문항) | 192 → 192 |
| DecisionPivot Core | 42.1 → 41.8 |

측정된 평가 항목에서 영어 판단 성능의 변화는 제한적이었습니다.

본 결과는 영어 성능의 향상이 아닌, **한국어 판단 능력을 강화하는 과정에서 기존 영어 판단 능력을 대체로 유지했다는 결과**로 해석하는 것이 적절합니다.

## 3. 알려진 한계 (Known Limitations)

본 모델은 한국어 판단 성능 개선을 목표로 개발되었으며, 일부 평가 영역에서는 학습 시작 모델 대비 성능 저하가 관찰되었습니다.

**독성 수준 판단 (RTP-LX)**

정확도가 44.4에서 39.0으로 하락했습니다.

동일 과제에서 측정한 RPS 기술 점수(RPS Skill Score)는 다음과 같습니다.

| 모델 | RPS Skill Score |
|---|---:|
| Adjudex-4B v7 | 33.76 |
| hdatf-Decision-4B-ko-v1 (보정 전) | 0.00 |
| hdatf-Decision-4B-ko-v1 (공개 버전) | 27.51 |

확률 보정에 사용된 온도 파라미터(2.5324)는 평가 벤치마크와 다른 출처의 독성 판단 개발 데이터셋인 BEEP을 기반으로 선정했습니다.

다만, 해당 보정 작업은 RTP-LX의 초기 RPS 기술 점수가 0.0임을 확인한 이후 진행되었습니다. 따라서 공개 버전의 성능을 해석할 때 이러한 사후 보정 과정을 고려해야 합니다.

**한국어 지식 평가 (KMMLU)**

정확도가 59.7에서 59.2로 0.5 하락했습니다.

**이미지 기반 판단 (Visual Decision-Making)**

학습 시작 모델의 이미지 인코더를 변경하지 않고 유지했습니다. 이미지 인코더를 구성하는 297개 텐서의 해시가 원본 모델과 일치함을 확인했습니다.

이미지 입력을 지원하지만, 한국어 이미지 기반 판단 성능에 대한 별도의 정량적 평가는 아직 수행하지 않았습니다.

## 4. 학습 방법 (Training Methodology)

### 모델 구성

| 항목 | 세부 정보 |
|---|---|
| 모델 규모 | 4B |
| 학습 시작 모델 | newsbang/adjudex-4b-v7 |
| 시작 모델 리비전 | ff4677a2 |
| 기반 모델 | Qwen/Qwen3.5-4B |
| 기반 모델 리비전 | 851bf6e8 |
| 학습 방식 | LoRA |
| LoRA Rank | 16 |
| Random Seeds | 21, 22, 23 |
| 시드별 학습 데이터 | 20,000건 |
| 시드별 학습 스텝 | 5,000 |
| 최대 시퀀스 길이 | 3,072 |
| 학습률 | 5e-5 |
| 손실 함수 | Cross-Entropy over Option Logits |
| Readout Head | Frozen |
| 가중치 병합 | Mean LoRA Delta |
| 최종 Temperature | 2.5324 |

### 학습 및 가중치 병합

Adjudex-4B v7을 학습 시작 모델로 사용해 세 개의 독립적인 랜덤 시드에서 LoRA 학습을 수행했습니다.

학습에는 선택지 로짓(option logits)에 대한 교차 엔트로피 손실 함수를 사용했으며, 판단 헤드(readout head)의 가중치는 고정했습니다.

학습 완료 후 세 LoRA 어댑터의 가중치 변화량(weight delta)을 평균하여 모델 본체에 병합했습니다.

최종 가중치 조합은 평가 벤치마크의 결과를 확인하기 전에 사전에 정의한 개발용 선정 기준에 따라 결정했습니다.

### 확률 보정 (Temperature Calibration)

최종 공개 모델에는 온도 스케일링(temperature scaling)을 적용했습니다.

- 시작 모델의 온도: 0.974
- 보정 배율: 2.6배
- 최종 적용 온도: 2.5324

온도 스케일링은 선택지별 확률 분포를 조정하지만, 최상위 선택지의 순위 및 argmax 결과는 변경하지 않습니다.

## 5. 학습 데이터 및 라이선스 (Training Data & Licensing)

학습 데이터는 한국어 이해, 자연어 추론, 독해, 정보 검색, 문장 분류 및 정책 판단 능력을 강화하기 위해 다양한 공개 데이터셋과 자체 합성 데이터로 구성했습니다.

| 데이터셋 | 구성 비율 | 라이선스 |
|---|---:|---|
| KoBEST 공식 학습용 분할 | 22% | CC BY-SA 4.0 |
| SQuARe 공식 학습용 분할 | 14% | MIT |
| MIRACL 한국어 학습용 분할 | 6% | 주석: Apache 2.0 / 위키백과 본문: CC BY-SA 3.0 |
| KorQuAD 1.0 학습용 분할 | 12% | CC BY-ND 2.0 KR |
| 영어 정책 판단 합성 데이터 | 10% | 자체 생성 데이터 |
| KLUE (NLI, MRC, RE, DST, TC, STS) | 31% | CC BY-SA 4.0 |
| NSMC | 5% | GitHub: CC0 1.0 / Hugging Face Hub: CC BY 2.0 |
| **합계** | **100%** | — |

SQuARe: Copyright 2023-present NAVER Cloud Corp.

영어 정책 판단 합성 데이터는 외부 저작물의 원문을 포함하지 않습니다.

### 데이터 전처리 및 평가 데이터 오염 방지

결정 모델의 학습 형식에 맞춰 지시문과 선택지 명칭을 새롭게 구성했습니다.

평가 데이터와의 중복 및 유사성을 줄이기 위해 다음 문항을 추가로 제외했습니다.

| 데이터셋 | 제외 문항 수 |
|---|---:|
| KoBEST | 240 |
| SQuARe | 62 |
| MIRACL | 202 |
| KorQuAD | 89 |
| **합계** | **593** |

다음 데이터는 학습에 사용하지 않았습니다.

- 평가 벤치마크의 원본 문항
- 평가 문항을 재표현한 데이터
- KMMLU 학습용 데이터
- NOLLI 및 RTP-LX 데이터
- GSM8K 형식의 학습 데이터

본 모델 저장소에는 학습 데이터셋의 원문이나 문항을 포함하지 않습니다.

## 6. 사용 방법 (Usage)

<p align="center"><img src="assets/decide.svg" width="100%" alt="HDATF decision scenes"></p>

본 모델은 Adjudex와 함께 공개된 원본 서빙 코드(`source/src/autojev`)를 그대로 사용합니다.

### 설치 및 서버 실행

```bash
pip install -r requirements.txt
cd source/src
AUTOJEV_CHECKPOINT=<모델 저장소 경로> AUTOJEV_HOST=127.0.0.1 PORT=8000 python -m autojev.server
```

### API 요청 예시

**Endpoint:** POST /v1/systemone

```json
{
  "model": "jev-latest",
  "state": "주문한 지 일주일이 지났는데 아직 배송 조회가 안 됩니다. 언제 오나요?",
  "questions": {
    "team": {
      "type": "choice",
      "instructions": "이 문의는 어느 부서가 맡아야 합니까?",
      "criteria": {
        "배송": null,
        "환불": null,
        "제품 불량": null,
        "회원 정보": null
      }
    }
  },
  "images": []
}
```

위 요청에 대해 본 모델은 **배송** 선택지에 **0.897(89.7%)**의 확률을 반환했습니다.

### 지원하는 판단 유형

| 유형 | API Type | 설명 |
|---|---|---|
| 선택형 판단 | choice | 최대 255개 선택지에 대한 판단 |
| 이진 판단 | noul | 예 또는 아니요에 대한 판단 |
| 척도 기반 판단 | score | 2~10단계 척도를 기반으로 한 평가 |

### 멀티모달 입력

단일 요청당 최대 4장의 이미지를 입력할 수 있습니다.

지원 형식은 PNG, JPEG, WEBP이며, 이미지는 Data URL 형태로 전달할 수 있습니다.

## 7. 활용 예: 데이터 온톨로지, 위키, 임베딩 검색 (Use Cases)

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

## 8. 라이선스 및 고지 (License & Notices)

본 모델은 **Apache License 2.0**에 따라 배포하며, 저장소에 `LICENSE` 및 `NOTICE` 파일을 제공합니다.

학습 시작 모델인 Adjudex-4B v7의 기존 `NOTICE` 내용을 유지합니다.

Qwen, Perplexity 및 Adjudex 관련 명칭은 모델의 기술적 계보와 출처를 명시하기 위한 것이며, 해당 개발 주체와의 공식적인 제휴, 후원 또는 보증 관계를 의미하지 않습니다.

각 학습 데이터셋의 라이선스는 앞서 명시한 조건을 따릅니다.

학습 데이터의 라이선스가 학습된 모델 가중치에 적용되는지에 대해서는 해당 라이선스 원문에 명시적인 규정이 없습니다.

본 모델은 자유 형식의 텍스트를 생성하지 않고 선택지에 대한 확률을 반환합니다. 당사는 이러한 모델의 특성과 학습 방식을 고려하여 모델 가중치를 학습 데이터의 변형물로 간주하지 않는 입장을 취하고 있습니다.

다만, 이는 당사의 해석이며 법률적 판단이나 공식적인 법률 자문을 구성하지 않습니다.

## 9. 개발 (Development)

본 모델은 **HDATF(현대에이티에프) LabChin**에서 개발했습니다.

**Developed by HDATF · LabChin**

## 10. 인용 (Citation)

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
