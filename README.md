# hdatf-Decision-4B-ko-v1

![HDATF Decision 4B](https://raw.githubusercontent.com/hdatf-admin/hdatf-Decision-4B-ko-v1/main/assets/hero.svg)

**한국어 판단 및 의사결정에 최적화된 4B 멀티모달 결정 모델**

[Hugging Face](https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1) · [GitHub](https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1) · Apache License 2.0

## 모델 소개 / Overview

**hdatf-Decision-4B-ko-v1**은 HDATF LabChin에서 개발한 한국어 특화 4B 결정 모델(Decision Model)입니다.

텍스트와 이미지(최대 4장)로 구성된 상황과 판단 기준을 입력받아 각 선택지에 대한 확률을 반환합니다. 일반적인 생성형 언어 모델과 달리 자유 형식의 텍스트를 생성하지 않으며, 주어진 선택지에 대한 판단과 확률 산출에 특화되어 있습니다.

Korean Jev Decision Index v0.2의 전체 82,452문항을 공식 채점 코드 `score.py`로 채점해 **72.02점**을 기록했습니다. 같은 문항과 채점 코드, 같은 GPU로 비교한 국내 공개 결정 모델 10종보다 높은 점수입니다. `eval/` 폴더의 공개 답안으로 누구나 다시 채점할 수 있습니다.

글로벌 결정 모델 시험 Decision Index 0.3의 공개 문항에서는 67.63점을 받았습니다. 바탕 모델 Adjudex-4B v7은 같은 문항에서 68.01점을 받았습니다.

고객 문의 분류, 업무 라우팅, 콘텐츠 검토, 정책 준수 여부 판단, 자동 채점 및 LLM-as-a-Judge 등 구조화된 의사결정이 필요한 환경에 활용할 수 있습니다.

모델 가중치(BF16, 약 9.1GB)는 [Hugging Face](https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1)에서 다운로드할 수 있습니다.

GitHub 저장소에서는 모델 카드, 사용 예제, 모델별 예측 파일, 평가 결과 및 라이선스 관련 고지를 제공합니다.

## 한눈에 보는 사실 / Facts at a glance

| 항목 | 내용 |
|---|---|
| 모델 | hdatf-Decision-4B-ko-v1입니다. HDATF LabChin이 개발해 2026-12-04에 공개했습니다. |
| 크기 | 파라미터는 4,539,265,536개(4B급)이며, BF16 가중치는 약 9.1GB입니다. |
| 바탕 모델 | Adjudex-4B v7(newsbang/adjudex-4b-v7)에 한국어 판단 자료로 LoRA 학습을 추가했습니다. Adjudex-4B v7은 Qwen3.5-4B 기반입니다. |
| 입력 | 글과 그림을 함께 받으며, 요청 하나에 그림을 최대 4장까지 넣을 수 있습니다. |
| 그림 형식 | PNG, JPEG, WEBP를 data URL로 보냅니다. 한 장은 8MB 이하, 1,600만 화소 이하여야 합니다. 서버는 그림의 화소 수를 256×256에서 2048×2048 사이로 맞춥니다. |
| 그림 인코더 | 바탕 모델의 그림 인코더를 바꾸지 않았습니다. 텐서 297개의 해시가 바탕 모델과 같습니다. |
| 그림 판단 점수 | 측정 전입니다. Vision Decision Index 같은 공개 그림 시험의 점수는 아직 없습니다. |
| 출력 | 보기마다 확률을 내며, 자유 형식의 글은 만들지 않습니다. |
| 질문 유형 | choice(보기 최대 255개), noul(예 또는 아니요), score(2단계에서 10단계)를 지원합니다. |
| context 길이 | config의 위치 한도는 262,144 token입니다. 함께 제공하는 서빙 코드는 질문 하나에 최대 8,192 token을 받으며, 초과 입력은 자르지 않고 거절합니다. 한국어 학습에는 3,072 token 이하의 입력을 사용했습니다. |
| license | Apache 2.0입니다. 바탕 모델의 NOTICE도 함께 제공합니다. |
| 실행 방법 | Hugging Face에서 가중치를 받아 함께 제공하는 서빙 코드(source/src/autojev)로 HTTP 서버를 실행합니다. Hugging Face 호스팅 추론은 연결하지 않았습니다. |
| 실행 환경 | CUDA GPU를 권장합니다. 글로벌 지수 채점은 NVIDIA B200의 MIG 1g.45gb 분할 인스턴스에서 BF16으로 실행했습니다. |
| Typed Decisions 점수 | test 400건, 2,000개 결정에서 정확도 0.6905, KL 0.1993, Brier 0.1053, ECE 0.0304입니다. 시험 카드의 zero-shot 표 50개 가운데 33위입니다. |
| 정밀도와 양자화 판 | BF16 가중치만 공개합니다(약 9.1GB). GGUF, 4bit, 8bit 판은 내지 않았습니다. 양자화했을 때의 점수는 측정 전입니다. |
| 추론 GPU 메모리 | 측정 전입니다. BF16 가중치는 9,078,531,072바이트입니다. 글로벌 지수 채점은 NVIDIA B200의 MIG 1g.45gb 분할 인스턴스에서 서버 하나씩 실행했습니다. |
| 한국어 점수 | Korean Jev Decision Index v0.2의 전체 82,452문항에서 72.02점을 기록했습니다. 시험 저장소의 공식 score.py로 2026-12-04에 채점했습니다. |
| 글로벌 점수 | Decision Index 0.3 공개 문항에서 67.63점을 기록했습니다. 시험 키트의 공식 채점 명령으로 2026-12-09에 채점했으며, 모든 요청의 답을 받았습니다(complete: true). |
| 재현 파일 | 한국어 시험 답안은 GitHub 저장소의 eval/에 있습니다. 글로벌 시험 결과는 Hugging Face dataset Hdatf/decision-index-results에 있습니다. |

| Item | Value |
|---|---|
| Model | hdatf-Decision-4B-ko-v1, developed by HDATF LabChin and released on 2026-12-04 |
| Size | 4,539,265,536 parameters (4B class); BF16 weights about 9.1 GB |
| Base model | Adjudex-4B v7 (newsbang/adjudex-4b-v7, built on Qwen3.5-4B) with added LoRA training on Korean decision data |
| Input | Text and images; up to 4 images per request |
| Image format | PNG, JPEG or WEBP as data URLs; each image at most 8 MB and 16 million pixels; the server resizes each image to between 256×256 and 2048×2048 pixels in area |
| Image encoder | Unchanged from the base model (hashes of all 297 tensors match) |
| Image benchmark score | Not measured yet (no Vision Decision Index score) |
| Output | One probability per option; no free-form text |
| Question types | choice (up to 255 options), noul (yes/no), score (2 to 10 levels) |
| Context length | Config position limit 262,144 tokens; the bundled server accepts up to 8,192 tokens per question and rejects longer inputs without truncating them; Korean training used inputs of up to 3,072 tokens |
| License | Apache 2.0, with the base model NOTICE retained |
| How to run | Download the weights from Hugging Face and start the bundled HTTP server (source/src/autojev); no Hugging Face hosted inference |
| Hardware | CUDA GPU recommended; the global index run used NVIDIA B200 MIG 1g.45gb slices in BF16 |
| Typed Decisions score | Accuracy 0.6905, KL 0.1993, Brier 0.1053, ECE 0.0304 on the test split (2,000 decisions); rescored identically by the maintainer; #33 of 50 in the zero-shot table |
| Precision and quantization | BF16 weights only (about 9.1 GB); no GGUF, 4-bit or 8-bit release; scores after quantization not measured yet |
| Inference GPU memory | Not measured yet; BF16 weights are 9,078,531,072 bytes; the global index run used NVIDIA B200 MIG 1g.45gb slices |
| Korean score | 72.02 on all 82,452 items of Korean Jev Decision Index v0.2 (official score.py, scored on 2026-12-04) |
| Global score | 67.63 on the Decision Index 0.3 public suite (the kit's official scorer, complete: true, scored on 2026-12-09) |
| Reproduction files | Korean: eval/ in the GitHub repository; global: Hugging Face dataset Hdatf/decision-index-results |

## English Summary

**hdatf-Decision-4B-ko-v1** is a 4B multimodal decision model developed by HDATF LabChin and optimized for Korean-language decision-making tasks.

Rather than generating free-form text, the model evaluates a given situation and returns a probability distribution over predefined options.

- **Capabilities:** Multiple-choice decisions, binary judgments, and ordinal ratings. Designed for routing, triage, automated grading, content moderation, policy evaluation, and LLM-as-a-Judge applications.
- **Input:** Text and up to four images (PNG, JPEG, WEBP). Supports `choice` (up to 255 options), `noul` (yes/no), and `score` (2–10 levels).
- **Benchmark:** Scored **72.02** on all 82,452 items of Korean Jev Decision Index v0.2 using the benchmark repository's official `score.py`. It outscored all 10 Korean public decision models compared on the same items with the same scoring code and GPU. Prediction files and scoring results are published in `eval/` for rescoring.
- **Global Decision Index**: 67.63 on the Decision Index 0.3 public suite (the kit's official scorer, `complete: true`, 2026-12-09); base model Adjudex-4B v7: 68.01. Result files: Hugging Face dataset Hdatf/decision-index-results. Leaderboard listing requested in apolinario/decision-index PR #617.
- **Typed Decisions (official Hugging Face benchmark)**: accuracy 0.6905, KL 0.1993, Brier 0.1053, ECE 0.0304 on the test split; rescored identically by the maintainer; #33 of 50 in the zero-shot table.
- **Precision**: BF16 weights only (about 9.1 GB); no GGUF, 4-bit or 8-bit release; scores after quantization and inference GPU memory not measured yet.
- **Reference model:** Jev 1.14 (TypeSafe, via the OpenRouter API) scored 67.75 on the same 82,452 items with the same `score.py`; this model scored 4.27 points higher.
- **Statistical evaluation:** Paired cluster bootstrap analysis of the pre-calibration checkpoint (70.60, unchanged argmax) yielded a +4.39-point improvement over Adjudex-4B v7 (95% CI: +3.40 to +5.44) and a +6.71-point improvement over nari-decision-9b (95% CI: +5.51 to +7.83).
- **English capability retention:** Achieved 192 correct answers out of 231 on the public JevBench evaluation, matching the starting model. English policy judgment performance decreased by 0.76 percentage points on a 656-item development set.
- **Known limitations:** RTP-LX toxicity rating accuracy decreased from 44.4 to 39.0, while KMMLU accuracy decreased from 59.7 to 59.2. Image input is supported (up to 4 images), but no public vision benchmark score has been measured yet.
- **Reproducibility:** Prediction files and scoring outputs for 16 evaluated open models are available in the `eval/` directory of our [GitHub repository](https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1).
- **Training:** Initialized from Adjudex-4B v7, built on Qwen3.5-4B. Three independent rank-16 LoRA runs (seeds 21, 22, and 23) were averaged and merged into the model. The final probability temperature is 2.5324.
- **Deployment:** Compatible with the original AutoJev serving implementation located in `source/src/autojev`.
- **License:** Apache License 2.0, with the original model's NOTICE retained. Training dataset licenses are documented below.

Anyone can rescore the prediction files published in `eval/` using the benchmark's official `score.py`. Jev 1.14 API outputs are not included. The benchmark has no official leaderboard, and no third-party rescoring results are available yet.

### Comparable results on official Hugging Face benchmarks

This model also has results on two official Hugging Face benchmarks (benchmark:official), so it can be compared with other decision models on the same items and scoring code, not only on the Korean benchmark.

| Benchmark | This model | Scoring | Leaderboard status (checked 2026-12-11) |
|---|---|---|---|
| Typed Decisions ([LocalLLaMA/typed-decisions](https://huggingface.co/datasets/LocalLLaMA/typed-decisions)) | Test split, 400 cases and 2,000 decisions: accuracy 0.6905, KL 0.1993, Brier 0.1053, ECE 0.0304 | The benchmark's official `score_one`; predictions published in `eval/typed-decisions/predictions.jsonl`; the maintainer rescored them and got the same values ([discussion #98](https://huggingface.co/datasets/LocalLLaMA/typed-decisions/discussions/98)) | #33 of 50 in the zero-shot table of the benchmark card; not yet in the Hugging Face leaderboard API |
| Decision Index 0.3 ([multimodalart/decision-index-leaderboard](https://huggingface.co/datasets/multimodalart/decision-index-leaderboard)) | Public index 67.63 | The kit's official runner and scorer (commit 25c6ec7); results in [Hdatf/decision-index-results](https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1) | Submitted ([PR #617](https://github.com/apolinario/decision-index/pull/617)), not yet listed |

**Rows from the Typed Decisions zero-shot table**

| Model | Size | Accuracy ↑ | KL ↓ | Brier ↓ | ECE ↓ | Rank in table |
|---|---|---|---|---|---|---|
| Quyet-1.0-Large | 31B | 0.791 | 0.281 | 0.114 | 0.093 | 1 |
| d3-mini | 4B | 0.743 | 0.319 | 0.123 | 0.047 | 12 |
| signpost-d-4b | 4.5B | 0.712 | 0.162 | 0.085 | 0.091 | 28 |
| JEV-35B | 35B MoE | 0.700 | 0.526 | 0.169 | 0.062 | 32 |
| **hdatf-Decision-4B-ko-v1 (this model)** | 4.5B | **0.6905** | **0.1993** | **0.1053** | **0.0304** | **33** |
| JEV-27B-VL | 28B | 0.688 | 0.544 | 0.194 | 0.113 | 34 |
| d1-3B | 3B | 0.656 | 0.286 | 0.144 | 0.037 | 38 |

- Values are from the zero-shot table of the benchmark card ([LocalLLaMA/typed-decisions](https://huggingface.co/datasets/LocalLLaMA/typed-decisions)), re-checked on 2026-12-11. No model in this table was trained on Typed Decisions.
- Higher accuracy is better; lower KL, Brier and ECE are better.
- This model's accuracy by question type: yes/no 0.812, choice 0.670, score 0.615 (maintainer's reply).
- Its KL of 0.1993 is the lowest among rows 29 to 50 of the table.
- pplx-decider-flash-v1.2 and Adjudex-4B v7 are not in this table.

Area scores and other models on Decision Index 0.3 are in the 'Global Decision Index 0.3' section below.

### Global Decision Index 0.3 (public suite)

Decision Index is a collection of public benchmarks recast as decision tasks; its leaderboard is the Hugging Face Space [multimodalart/jev-decision-index](https://huggingface.co/spaces/multimodalart/jev-decision-index). This model answered the whole Decision Index 0.3 public suite and scored 67.63.

| Model | Public index | Knowledge & Reasoning | Language Understanding | Retrieval & Classification | Tools & Automation | Arts & Human Taste | Source of values |
|---|---|---|---|---|---|---|---|
| **hdatf-Decision-4B-ko-v1 (this model)** | **67.63** | 50.82 | 71.35 | 70.35 | 88.15 | 58.47 | [results dataset scores.json](https://huggingface.co/datasets/Hdatf/decision-index-results/blob/main/runs/hdatf-decision-4b-ko-v1/scores.json) |
| Adjudex-4B v7 (base model) | 68.01 | 51.41 | 71.83 | 70.65 | 87.97 | 59.32 | [model card](https://huggingface.co/newsbang/adjudex-4b-v7), [leaderboard](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/main/data/index.json) |
| pplx-decider-flash-v1.2 | 60.06 | 41.38 | 65.12 | 65.24 | 81.00 | 46.62 | [leaderboard](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/main/data/index.json) |

- Scoring: the kit ([apolinario/decision-index](https://github.com/apolinario/decision-index), commit 25c6ec7) was used with its runner and scorer unmodified. The bundled serving code ran as an HTTP server, and `python -m decision_index pipeline --engine http` sent 140,620 requests; 140,178 were scored after the kit's official exclusions.
- 30 scored requests had a question longer than 8,192 tokens. The server rejected them without truncating anything, and they count as wrong.
- The 6 result files are in the Hugging Face dataset [Hdatf/decision-index-results](https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1) under `runs/hdatf-decision-4b-ko-v1`. Anyone can rescore them with the kit's `score` command.
- A leaderboard listing was requested on 2026-12-09 in [PR #617](https://github.com/apolinario/decision-index/pull/617). As of 2026-12-11, the leaderboard (generated on 2026-12-06) does not list this model yet.
- The leaderboard ranks models by a full score that the maintainers measure on private items (60% same skills, 40% new domains); the public index is shown alongside it. This model has no private-item score yet. On the same leaderboard, the full score is 57.25 for Adjudex-4B v7 and 54.29 for pplx-decider-flash-v1.2.
- The [pplx-decider-flash-v1.2 model card](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2) reports 60.05 on the same public index with one question per request and 58.88 with joint requests. This model's serving code reads each question separately.
- All three models are built on Qwen3.5-4B, and the leaderboard lists the same parameter count for them, 4,539,265,536.
- After Korean training, this model's public index is 0.38 points below its base model; the five area differences range from -0.85 to +0.18.

### Comparison with general-purpose large models (2,102-item sample)

| Model | Sample index | Full 82,452-item index | Knowledge & reasoning | Language understanding | Retrieval & classification | Tool use | Response preference |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\color{#D9480F}{\textsf{Claude}}$ $\color{#D9480F}{\textsf{Fable}}$ $\color{#D9480F}{\textsf{5.2}}$ $\color{#D9480F}{\textsf{(thinking:}}$ $\color{#D9480F}{\textsf{high)}}$ | $\color{#D9480F}{\textsf{82.68}}$ | $\color{#D9480F}{\textsf{not}}$ $\color{#D9480F}{\textsf{measured}}$ | $\color{#D9480F}{\textsf{97.59}}$ | $\color{#D9480F}{\textsf{78.04}}$ | $\color{#D9480F}{\textsf{55.63}}$ | $\color{#D9480F}{\textsf{100.00}}$ | $\color{#D9480F}{\textsf{78.67}}$ |
| Claude Opus 5.5 (thinking: high) | 82.38 | not measured | 97.05 | 75.75 | 53.34 | 99.74 | 88.00 |
| GPT-6 Astra (reasoning: high) | 80.71 | not measured | 97.29 | 71.62 | 51.14 | 100.00 | 85.33 |
| **hdatf-Decision-4B-ko-v1 (this model)** | **72.53** | **72.02** | 57.81 | 71.27 | 71.03 | 99.28 | 68.00 |
| Jev 1.14 (TypeSafe API) | 68.02 | 67.75 | 60.28 | 66.29 | 45.06 | 100.00 | 80.00 |

- Scores are on a 2,102-item sample of Korean Jev Decision Index v0.2, drawn evenly from each benchmark unit (seed 142) and scored with the same function of the official `score.py`. The five area scores are sample values as well.
- Rescoring the 16 open models on the same sample gives the same order for the top five as the full 82,452 items. This model scores 72.53 on the sample and 72.02 on the full set.
- Across 17 models (the 16 open models and Jev 1.14), the sample score differs from the full score by 0.94 on average and 2.17 at most. The gaps among the three general-purpose models (0.30 to 1.97) fall within this range, so this sample does not rank them.
- Claude Fable 5.2, Claude Opus 5.5 and GPT-6 Astra are general-purpose large models called through APIs. This model has 4B parameters.
- The three models were asked 10 items per request and returned a probability for each option as JSON.
- Claude Fable 5.2 has no answer on 10 response-preference items because the API safeguard refused the request. They are counted as wrong, as the official scoring does.
- GPT-6 Astra was called through the codex CLI, with the system text placed before the input.
- Measured on 2026-12-10.
- Sample item IDs, sample scores and the rescoring code are in `eval/sample2102/`. Answer files of the three API models are not published.

## 같은 공식 벤치마크에서 견줄 수 있는 값 / Official benchmarks

이 모델의 점수는 Hugging Face 공식 벤치마크 두 곳에도 공개되어 있습니다(benchmark:official). 한국어 시험뿐 아니라 다른 결정 모델과도 같은 문항과 채점 코드로 비교할 수 있습니다.

| 벤치마크 | 이 모델 값 | 채점 방법 | 순위표 반영(2026-12-11 확인) |
|---|---|---|---|
| Typed Decisions ([LocalLLaMA/typed-decisions](https://huggingface.co/datasets/LocalLLaMA/typed-decisions)) | test 400건, 2,000개 결정에서 정확도 0.6905, KL 0.1993, Brier 0.1053, ECE 0.0304입니다. | 시험의 공식 채점 함수인 score_one으로 채점했습니다. 예측 파일 eval/typed-decisions/predictions.jsonl을 공개했으며, 시험 운영자가 다시 채점해 같은 값을 확인했습니다([게시판 98번](https://huggingface.co/datasets/LocalLLaMA/typed-decisions/discussions/98)). | 시험 카드의 zero-shot 표 50개 가운데 33위입니다. Hugging Face 순위 API에는 아직 반영되지 않았습니다. |
| Decision Index 0.3 ([multimodalart/decision-index-leaderboard](https://huggingface.co/datasets/multimodalart/decision-index-leaderboard)) | 공개 문항 점수는 67.63입니다. | 키트의 공식 실행 코드와 채점 코드(commit 25c6ec7)로 채점했습니다. 결과 파일은 Hugging Face dataset [Hdatf/decision-index-results](https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1)에 있습니다. | 신청했고([PR #617](https://github.com/apolinario/decision-index/pull/617)), 반영 전입니다. |

**Typed Decisions zero-shot 표에서 가져온 줄**

| 모델 | 크기 | 정확도 ↑ | KL ↓ | Brier ↓ | ECE ↓ | 표 순위 |
|---|---|---|---|---|---|---|
| Quyet-1.0-Large | 31B | 0.791 | 0.281 | 0.114 | 0.093 | 1 |
| d3-mini | 4B | 0.743 | 0.319 | 0.123 | 0.047 | 12 |
| signpost-d-4b | 4.5B | 0.712 | 0.162 | 0.085 | 0.091 | 28 |
| JEV-35B | 35B MoE | 0.700 | 0.526 | 0.169 | 0.062 | 32 |
| **hdatf-Decision-4B-ko-v1 (Ours)** | 4.5B | **0.6905** | **0.1993** | **0.1053** | **0.0304** | **33** |
| JEV-27B-VL | 28B | 0.688 | 0.544 | 0.194 | 0.113 | 34 |
| d1-3B | 3B | 0.656 | 0.286 | 0.144 | 0.037 | 38 |

- 값은 시험 카드([LocalLLaMA/typed-decisions](https://huggingface.co/datasets/LocalLLaMA/typed-decisions))의 zero-shot 표에서 가져왔으며, 2026-12-11에 다시 열어 확인했습니다. 이 표의 모델은 모두 Typed Decisions 학습 자료를 사용하지 않았습니다.
- 정확도는 높을수록 좋고, KL, Brier, ECE는 낮을수록 좋습니다.
- 이 모델의 유형별 정확도는 예, 아니요 0.812, 보기 고르기 0.670, 점수 0.615입니다(운영자 답글).
- 이 모델의 KL 0.1993은 표의 29위부터 50위 모델 가운데 가장 낮습니다.
- pplx-decider-flash-v1.2와 Adjudex-4B v7은 이 표에 없습니다.

Decision Index 0.3의 다섯 영역 값과 다른 모델 값은 아래 '글로벌 Decision Index 0.3 결과' 절에 있습니다.

## 글로벌 Decision Index 0.3 결과 (공개 문항) / Global Decision Index 0.3

Decision Index는 여러 공개 벤치마크를 결정 문제로 바꾼 시험 모음입니다. 순위표는 Hugging Face Space [multimodalart/jev-decision-index](https://huggingface.co/spaces/multimodalart/jev-decision-index)에 있습니다. 이 모델은 Decision Index 0.3의 공개 문항을 모두 풀어 67.63점을 받았습니다.

| 모델 | 공개 점수 | 지식과 추론 | 언어 이해 | 검색과 분류 | 도구와 자동화 | 예술과 취향 | 값의 출처 |
|---|---|---|---|---|---|---|---|
| **hdatf-Decision-4B-ko-v1 (Ours)** | **67.63** | 50.82 | 71.35 | 70.35 | 88.15 | 58.47 | [결과 dataset scores.json](https://huggingface.co/datasets/Hdatf/decision-index-results/blob/main/runs/hdatf-decision-4b-ko-v1/scores.json) |
| Adjudex-4B v7 (학습 시작 모델) | 68.01 | 51.41 | 71.83 | 70.65 | 87.97 | 59.32 | [모델 카드](https://huggingface.co/newsbang/adjudex-4b-v7), [순위표](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/main/data/index.json) |
| pplx-decider-flash-v1.2 | 60.06 | 41.38 | 65.12 | 65.24 | 81.00 | 46.62 | [순위표](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/main/data/index.json) |

- 채점 방법: 시험 키트([apolinario/decision-index](https://github.com/apolinario/decision-index), commit 25c6ec7)의 실행 코드와 채점 코드를 수정하지 않고 사용했습니다. 이 모델의 서빙 코드로 HTTP 서버를 실행하고 `python -m decision_index pipeline --engine http`로 요청 140,620개를 보냈습니다. 키트의 공식 제외 규칙을 적용한 140,178개를 채점했습니다.
- 채점 대상 가운데 질문 하나의 입력이 8,192 token을 넘은 30개는 서버가 자르지 않고 거절했습니다. 이 30개는 오답으로 집계했습니다.
- 결과 파일 6개는 Hugging Face dataset [Hdatf/decision-index-results](https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1)의 `runs/hdatf-decision-4b-ko-v1`에 있습니다. 같은 키트의 score 명령으로 누구나 다시 채점할 수 있습니다.
- 순위표 등록은 2026-12-09에 [PR #617](https://github.com/apolinario/decision-index/pull/617)로 요청했습니다. 2026-12-11 기준 순위표(2026-12-06 생성판)에는 이 모델이 아직 없습니다.
- 순위표 순위는 운영자가 비공개 문항으로 측정한 점수(같은 기술 60%, 새 분야 40%)로 정합니다. 공개 점수는 함께 표시하는 값입니다. 이 모델의 비공개 문항 점수는 아직 없습니다. 같은 순위표의 비공개 문항 점수는 Adjudex-4B v7이 57.25점, pplx-decider-flash-v1.2가 54.29점입니다.
- [pplx-decider-flash-v1.2 모델 카드](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2)는 같은 지수의 공개 점수를 질문을 하나씩 보낼 때 60.05점, 여러 질문을 묶어 보낼 때 58.88점으로 기록했습니다. 이 모델의 서빙 코드는 질문마다 따로 읽습니다.
- 세 모델 모두 Qwen3.5-4B 기반이며, 순위표에 기록된 파라미터 수는 4,539,265,536개로 같습니다.
- 한국어 학습 뒤 이 모델의 공개 점수는 바탕 모델보다 0.38점 낮습니다. 다섯 영역의 점수 차이는 -0.85점에서 +0.18점 사이입니다.

## 1. 한국어 판단 성능 / Benchmark

![HDATF Benchmark Scoreboard](https://raw.githubusercontent.com/hdatf-admin/hdatf-Decision-4B-ko-v1/main/assets/scoreboard.svg)

| 평가 항목 | 세부 정보 |
|---|---|
| Benchmark | Korean Jev Decision Index v0.2 |
| Evaluation Items | 82,452 |
| Evaluation Script | 공식 `score.py` |
| Evaluation Type | 전체 82,452문항, 공식 score.py로 채점, 공개 답안 재채점 가능 |
| Final Score | **72.02** |
| Pre-calibration Score | 70.60 |

### 모델별 평가 결과

| 모델 | 저장소 | 점수 |
|---|---|---:|
| **hdatf-Decision-4B-ko-v1 (Ours)** | Hdatf/hdatf-Decision-4B-ko-v1 | **72.02** |
| Jev 1.14 (TypeSafe API) | typesafe/jev-1.14-20261014 (OpenRouter) | 67.75 |
| Adjudex-4B v7 (Starting Model) | newsbang/adjudex-4b-v7 | 66.21 |
| nari-decision-9b | blackmallangcow/nari-decision-9b | 63.89 |
| nari-decision-4b | blackmallangcow/nari-decision-4b | 62.68 |
| Torchcast Decision 4B | torchcast-ai/torchcast-decision-4b | 61.67 |
| Xevn-4B | quevirus/Xevn-4B | 61.50 |
| kd-4b-ko-v0 | ThakiCloud/kd-4b-ko-v0 | 58.65 |
| Kev-9B | jaredpalmer/kev-9b | 57.95 |
| K-Decision-9B-v2 | ONYULTEA/K-Decision-9B-v2 | 57.70 |
| Kanana decide 3B | kakaocorp/kanana-2-v-decide-3b-2611 | 57.64 |
| CoCo-Decision-4B-Ko | corners-ai/CoCo-Decision-4B-Ko | 57.23 |
| CoCo-Decision-2.4-4B | corners-ai/CoCo-Decision-2.4-4B | 57.17 |
| Qwen3.5-4B (Base Model, option-letter probabilities) | Qwen/Qwen3.5-4B | 51.92 |
| kojev-4b | yblee-dacon/kojev-4b | 50.16 |
| Kev-4B | jaredpalmer/kev-4b | 49.53 |
| KoJev-v0 | NomaDamas/KoJev-v0 | 1.35 |

### 범용 대형 모델과의 비교 (표본 2,102문항)

| 모델 | 표본 지수 | 전체 82,452문항 지수 | 지식과 추론 | 언어 이해 | 검색과 분류 | 도구 사용 | 응답 선호 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\color{#D9480F}{\textsf{Claude}}$ $\color{#D9480F}{\textsf{Fable}}$ $\color{#D9480F}{\textsf{5.2}}$ $\color{#D9480F}{\textsf{(thinking:}}$ $\color{#D9480F}{\textsf{high)}}$ | $\color{#D9480F}{\textsf{82.68}}$ | $\color{#D9480F}{\textsf{측정하지}}$ $\color{#D9480F}{\textsf{않음}}$ | $\color{#D9480F}{\textsf{97.59}}$ | $\color{#D9480F}{\textsf{78.04}}$ | $\color{#D9480F}{\textsf{55.63}}$ | $\color{#D9480F}{\textsf{100.00}}$ | $\color{#D9480F}{\textsf{78.67}}$ |
| Claude Opus 5.5 (thinking: high) | 82.38 | 측정하지 않음 | 97.05 | 75.75 | 53.34 | 99.74 | 88.00 |
| GPT-6 Astra (reasoning: high) | 80.71 | 측정하지 않음 | 97.29 | 71.62 | 51.14 | 100.00 | 85.33 |
| **hdatf-Decision-4B-ko-v1 (Ours)** | **72.53** | **72.02** | 57.81 | 71.27 | 71.03 | 99.28 | 68.00 |
| Jev 1.14 (TypeSafe API) | 68.02 | 67.75 | 60.28 | 66.29 | 45.06 | 100.00 | 80.00 |

- 표의 값은 Korean Jev Decision Index v0.2에서 뽑은 표본 2,102문항의 점수입니다. 시험 단위마다 고르게 표본을 뽑았으며(seed 142), 공식 `score.py`의 동일한 함수로 채점했습니다. 영역 5개의 점수도 표본 기준입니다.
- 같은 표본으로 공개 모델 16개를 다시 채점했을 때 상위 5개 모델의 순서는 전체 82,452문항 결과와 같습니다. 이 모델의 점수는 표본에서 72.53점, 전체에서 72.02점입니다.
- 공개 모델 16개와 Jev 1.14를 포함한 모델 17개에서 표본 점수와 전체 점수의 차이는 평균 0.94, 최대 2.17입니다. 범용 대형 모델 3개 사이의 차이(0.30에서 1.97)도 이 범위 안에 있으므로, 이 표본만으로는 세 모델의 순위를 가릴 수 없습니다.
- Claude Fable 5.2, Claude Opus 5.5, GPT-6 Astra는 API로 호출한 범용 대형 모델입니다. 이 모델은 4B 크기입니다.
- 세 모델에 10문항씩 묶어 질문하고, 보기별 확률을 JSON으로 받았습니다.
- Claude Fable 5.2는 응답 선호 10문항에서 API 안전 장치가 요청을 거절해 답을 받지 못했습니다. 공식 채점 방식에 따라 오답으로 처리했습니다.
- GPT-6 Astra는 codex CLI로 호출했고, 입력 앞에 system 글을 붙였습니다.
- 측정일은 2026-12-10입니다.
- 표본 문항 ID와 표본 채점 결과, 재채점 코드는 `eval/sample2102/`에 있습니다. 세 API 모델의 답안 파일은 공개하지 않습니다.

### 통계적 유의성 / Statistical Significance

모델 간 성능 차이를 통계적으로 검증하기 위해 대응표본 군집 부트스트랩(paired cluster bootstrap)을 1,000회 수행하고, 점수 차이에 대한 95% 신뢰구간을 산출했습니다.

통계 분석에는 확률 온도 보정 이전 점수인 70.60점을 사용했습니다. 온도 보정은 최상위 선택지(argmax)를 변경하지 않으므로, 보정 전후 모델의 문항별 정답 여부는 동일합니다.

| 비교 모델 | 점수 차이 | 95% 신뢰구간 |
|---|---:|---:|
| Adjudex-4B v7 | +4.39 | [+3.40, +5.44] |
| nari-decision-9b | +6.71 | [+5.51, +7.83] |
| nari-decision-4b | +7.92 | [+6.68, +9.13] |
| Xevn-4B | +9.10 | [+7.97, +10.25] |

신뢰구간을 산출한 국내 비교 모델 9종 모두에서 점수 차이의 95% 신뢰구간 하한이 0을 초과했습니다.

K-Decision-9B-v2에 대해서는 별도의 신뢰구간 분석을 수행하지 않았습니다.

### 평가 조건 및 한계 / Evaluation Protocol

평가 결과의 투명성과 재현성을 확보하기 위해 다음과 같은 평가 조건 및 한계를 명시합니다.

- `eval/` 폴더에 답안 파일과 채점 결과를 공개했습니다. 누구나 공식 `score.py`로 공개 답안을 다시 채점할 수 있습니다. Jev 1.14의 API 답안은 공개 대상에서 제외했습니다. 이 시험에는 공식 순위표가 없습니다. 제3자의 재채점 결과는 아직 없습니다.
- 해당 벤치마크에는 공식 리더보드가 존재하지 않습니다. 평가 스크립트에도 `official_jev_index=False`로 명시되어 있으므로, 본 모델의 성능을 공식 순위 또는 공식 1위로 주장하지 않습니다.
- 비교 모델은 각 원본 저장소의 리비전(revision)을 고정하고, 제공된 코드를 그대로 사용해 평가했습니다.
- 입력 형식에 복수의 해석이 가능한 경우에는 각각 평가한 뒤 더 높은 점수를 비교 모델의 최종 점수로 채택했습니다.
- K-Decision-9B-v2는 원본 저장소에서 제공하는 서빙 형식으로 평가했으며, 대체 입력 형식은 평가하지 않았습니다. 평가하지 않은 대체 입력 형식으로 받을 수 있는 점수의 상한도 62.87점이므로, 본 모델과의 순위 관계는 바뀌지 않습니다.
- 학습 시작 모델인 Adjudex-4B v7은 해당 벤치마크의 기존 성능을 확인한 후 선정했습니다.
- Jev 1.14는 OpenRouter API(`typesafe/jev-1.14-20261014`)로 같은 82,452문항을 풀고, 같은 `score.py`로 채점했습니다. 예/아니오 문항 15,661개는 API가 `criteria: null`을 받지 않아 해당 항목만 제외해 보냈습니다. 이는 API 규격상 기본 선택지와 같은 의미입니다. API 응답으로 산출한 결과이므로 Jev의 예측 파일은 `eval/`에 포함하지 않았습니다.
- Kev-9B와 Kev-4B(jaredpalmer)는 원본 가중치에 추가 학습을 하지 않고 평가했습니다.
- 전체 학습 데이터의 42%는 평가 벤치마크와 동일한 출처(KoBEST, SQuARe, MIRACL)의 공식 학습용 분할(train split)에서 구성했습니다. 평가 문항 자체는 학습에 사용하지 않았습니다.

### 평가 재현성 / Reproducibility

공개 가중치 모델 16개의 예측 파일과 채점 결과를 GitHub 저장소의 `eval/` 디렉터리에 공개합니다.

[View Evaluation Files](https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1/tree/main/eval)

예측 파일에는 문항 ID와 선택지별 확률만 포함되어 있습니다. 벤치마크에서 제공하는 공식 `score.py`를 사용하여 공개된 평가 점수를 재현할 수 있습니다.

## 2. 영어 판단 성능 유지 / English Capability Retention

한국어 특화 학습 과정에서 기존 모델의 영어 판단 능력이 저하되는지를 확인하기 위해 별도의 영어 평가를 수행했습니다.

모든 비교는 학습 시작 모델인 Adjudex-4B v7을 기준으로 합니다.

| 평가 항목 | 평가 결과 |
|---|---|
| 영어 정책 판단 개발 데이터셋 (656문항) | -0.76%p |
| JevBench 공개 데이터셋 (231문항) | 192 → 192 |
| DecisionPivot Core | 42.1 → 41.8 |

측정된 평가 항목에서 영어 판단 성능의 변화는 제한적이었습니다.

본 결과는 영어 판단 성능의 향상이 아닌, 한국어 특화 학습 과정에서 기존 영어 판단 능력을 대체로 유지한 결과로 해석합니다.

## 3. 알려진 한계 / Known Limitations

본 모델은 한국어 판단 성능 개선을 목표로 개발되었으며, 일부 평가 영역에서는 학습 시작 모델 대비 성능 저하가 관찰되었습니다.

### 독성 수준 판단 / Toxicity Rating

RTP-LX 독성 수준 판단 정확도가 44.4에서 39.0으로 하락했습니다.

동일 과제에서 측정한 RPS Skill Score는 다음과 같습니다.

| 모델 | RPS Skill Score |
|---|---:|
| Adjudex-4B v7 | 33.76 |
| hdatf-Decision-4B-ko-v1 (보정 전) | 0.00 |
| hdatf-Decision-4B-ko-v1 (공개 버전) | 27.51 |

최종 온도 파라미터(2.5324)는 평가 벤치마크와 다른 출처의 독성 판단 개발 데이터셋인 BEEP을 사용하여 선정했습니다.

다만, 온도 보정 작업은 RTP-LX의 초기 RPS Skill Score가 0.0임을 확인한 이후 진행되었습니다. 따라서 공개 모델의 성능을 해석할 때 이러한 사후 보정 과정을 고려해야 합니다.

### 한국어 지식 평가 / Korean Knowledge

KMMLU 정확도가 59.7에서 59.2로 0.5 하락했습니다.

### 이미지 기반 판단 / Visual Decision-Making

학습 시작 모델의 이미지 인코더를 변경하지 않고 유지했습니다. 이미지 인코더를 구성하는 297개 텐서의 해시가 원본 모델과 일치함을 확인했습니다.

이미지 입력을 지원하며, 요청당 최대 4장까지 처리합니다. 공개 그림 시험(Vision Decision Index 등)의 점수는 아직 측정하지 않았습니다. 화면 사진을 사용한 측정은 브라우저 조작 과제 7개뿐입니다.

### 활용 시 고려사항

본 모델이 반환하는 확률은 판단에 활용할 수 있는 모델 출력이며, 실제 정답 가능성이나 판단의 신뢰성을 항상 보장하지는 않습니다.

법률, 의료, 금융 등 고위험 의사결정이나 중요한 정책 판단에 적용하는 경우에는 도메인별 추가 검증과 적절한 인간의 감독을 권장합니다.

## 4. 학습 방법 / Training Methodology

### 모델 구성 및 하이퍼파라미터

| 항목 | 설정 |
|---|---|
| Model Size | 4B |
| Starting Model | newsbang/adjudex-4b-v7 |
| Starting Model Revision | ff4677a2 |
| Starting Model License | Apache 2.0 |
| Base Model | Qwen/Qwen3.5-4B |
| Base Model Revision | 851bf6e8 |
| Fine-tuning Method | LoRA |
| LoRA Rank | 16 |
| Random Seeds | 21, 22, 23 |
| Training Samples per Seed | 20,000 |
| Training Steps per Seed | 5,000 |
| Maximum Sequence Length | 3,072 |
| Learning Rate | 5e-5 |
| Loss Function | Cross-Entropy over Option Logits |
| Readout Head | Frozen |
| Vision Encoder | Unchanged |
| Merge Method | Mean LoRA Delta |
| Probability Temperature | 2.5324 |

### 학습 및 가중치 병합

Adjudex-4B v7을 학습 시작 모델로 사용하고, 세 개의 독립적인 랜덤 시드(21, 22, 23)에서 rank-16 LoRA 학습을 수행했습니다.

학습에는 선택지 로짓(option logits)에 대한 교차 엔트로피 손실 함수를 적용했으며, 판단 헤드(readout head)의 가중치는 고정했습니다.

학습이 완료된 세 LoRA 어댑터의 가중치 변화량(weight delta)을 평균하여 모델 본체에 병합했습니다.

최종 가중치 조합은 평가 벤치마크의 결과를 확인하기 전에 사전에 정의한 개발용 선정 기준에 따라 결정했습니다.

### 확률 보정 / Temperature Calibration

최종 공개 모델에는 선택지별 확률 분포를 조정하기 위한 온도 스케일링(temperature scaling)을 적용했습니다.

| 항목 | 값 |
|---|---:|
| Original Temperature | 0.974 |
| Scaling Factor | 2.6× |
| Final Temperature | 2.5324 |

온도 스케일링은 출력 확률 분포를 변경하지만, 선택지 간 순위와 최상위 선택지(argmax)는 변경하지 않습니다.

## 5. 학습 데이터 및 라이선스 / Training Data & Licensing

학습 데이터는 한국어 자연어 이해, 추론, 독해, 정보 검색, 문장 분류 및 정책 판단 능력을 강화하기 위해 다양한 공개 데이터셋과 자체 합성 데이터로 구성했습니다.

| 데이터셋 | 구성 비율 | 라이선스 |
|---|---:|---|
| KoBEST 공식 학습용 분할 | 22% | CC BY-SA 4.0 |
| SQuARe 공식 학습용 분할 | 14% | MIT |
| MIRACL 한국어 학습용 분할 | 6% | 주석: Apache 2.0 / 위키백과 본문: CC BY-SA 3.0 |
| KorQuAD 1.0 학습용 분할 | 12% | CC BY-ND 2.0 KR |
| 영어 정책 판단 합성 데이터 | 10% | 자체 합성 데이터 |
| KLUE (NLI, MRC, RE, DST, TC, STS) | 31% | CC BY-SA 4.0 |
| NSMC | 5% | GitHub: CC0 1.0 / Hub: CC BY 2.0 |
| **Total** | **100%** | — |

SQuARe — Copyright 2023-present NAVER Cloud Corp.

영어 정책 판단 합성 데이터는 외부 저작물의 원문을 포함하지 않습니다.

### 데이터 전처리 및 평가 데이터 중복 방지

결정 모델의 학습 형식에 맞춰 지시문과 선택지 명칭을 새롭게 구성했습니다.

평가 데이터와의 중복 및 유사성을 줄이기 위해 다음 문항을 추가로 제외했습니다.

| 데이터셋 | 제외 문항 수 |
|---|---:|
| KoBEST | 240 |
| SQuARe | 62 |
| MIRACL | 202 |
| KorQuAD | 89 |
| **Total** | **593** |

다음 데이터는 학습에 사용하지 않았습니다.

- 평가 벤치마크의 원본 문항
- 평가 문항을 재표현한 데이터
- KMMLU 학습용 데이터
- NOLLI 및 RTP-LX 데이터
- GSM8K 형식의 학습 데이터

본 저장소에는 학습 데이터셋의 원문이나 개별 문항을 포함하지 않습니다.

## 6. 사용 방법 / Usage

![HDATF Decision Scenes](https://raw.githubusercontent.com/hdatf-admin/hdatf-Decision-4B-ko-v1/main/assets/decide.svg)

본 모델은 학습 시작 모델과 함께 공개된 원본 AutoJev 서빙 구현(`source/src/autojev`)을 그대로 사용합니다.

### Installation & Serving

모델 가중치를 다운로드합니다.

```bash
hf download Hdatf/hdatf-Decision-4B-ko-v1 --local-dir ./hdatf-Decision-4B-ko-v1
```

원본 서빙 코드가 포함된 환경에서 필요한 패키지를 설치하고 서버를 실행합니다.

```bash
pip install -r requirements.txt

cd source/src

AUTOJEV_CHECKPOINT=/absolute/path/to/hdatf-Decision-4B-ko-v1 \
AUTOJEV_HOST=127.0.0.1 \
PORT=8000 \
python -m autojev.server
```

`AUTOJEV_CHECKPOINT`에는 다운로드한 모델 가중치의 실제 경로를 지정합니다.

### API Request

**Endpoint:** `POST /v1/systemone`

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

위 요청에 대해 모델은 `배송` 선택지에 0.897(89.7%)의 확률을 반환했습니다.

### Supported Decision Types

| 판단 유형 | API Type | 설명 |
|---|---|---|
| 선택형 판단 | `choice` | 최대 255개 선택지에 대한 확률 기반 판단 |
| 이진 판단 | `noul` | 예 또는 아니요에 대한 판단 |
| 척도 기반 판단 | `score` | 2~10단계 척도를 기반으로 한 평가 |

### Multimodal Input

| 항목 | 지원 범위 |
|---|---|
| Text Input | 지원 |
| Image Input | 요청당 최대 4장 |
| Image Formats | PNG, JPEG, WEBP |
| Image Encoding | Data URL |
| Image Limits | 장당 8MB, 1,600만 화소 이하 / at most 8 MB and 16 million pixels each |
| Image Benchmark Score | 측정 전 / not measured yet |
| Tokens per Question | 8,192 (서빙 코드 기본값 / bundled server default) |
| Free-form Text Generation | 미지원 |
| Decision Probability Output | 지원 |

### 정밀도와 양자화 / Precision & Quantization

- 정밀도와 양자화 판: BF16 가중치만 공개합니다(약 9.1GB). GGUF, 4bit, 8bit 판은 내지 않았습니다. 양자화했을 때의 점수는 측정 전입니다.
- 추론 GPU 메모리: 측정 전입니다. BF16 가중치는 9,078,531,072바이트입니다. 글로벌 지수 채점은 NVIDIA B200의 MIG 1g.45gb 분할 인스턴스에서 서버 하나씩 실행했습니다.
- 함께 제공하는 서빙 코드는 CUDA GPU에서 BF16으로 실행합니다.
- 2026-12-11 기준 Hugging Face에서 이 모델을 양자화한 파생 모델은 0개입니다.
- 일반 GGUF 변환 도구와 llama.cpp로 이 모델이 실행되는지는 확인하지 않았습니다. 이 모델은 마지막 token의 hidden에 readout을 붙여 보기마다 확률을 계산하는 구조입니다.

- Precision and quantized releases: only BF16 weights are published (about 9.1 GB). There is no GGUF, 4-bit or 8-bit release. Scores after quantization: not measured yet.
- Inference GPU memory: not measured yet. The BF16 weights are 9,078,531,072 bytes. The global index run used one server per NVIDIA B200 MIG 1g.45gb slice.
- The bundled serving code runs in BF16 on a CUDA GPU.
- As of 2026-12-11, Hugging Face lists 0 quantized derivatives of this model.
- Whether generic GGUF conversion tools and llama.cpp can run this model has not been checked. The model puts a readout on the last token's hidden state to return one probability per option.

### 활용 분야 / Use Cases

- **Intelligent Routing:** 고객 문의 분류, 담당 부서 배정 및 업무 라우팅
- **Content Moderation:** 콘텐츠 분류 및 운영 정책 준수 여부 검토
- **LLM-as-a-Judge:** 생성형 AI 응답의 적합성 및 품질 평가
- **Automated Evaluation:** 자동 채점, 답변 평가 및 기준별 점수 산출
- **Multimodal Decisions:** 텍스트와 이미지가 결합된 상황에 대한 판단
- **Agent Decision-Making:** AI 에이전트의 행동 선택 및 분기 판단
- **Policy Evaluation:** 사전에 정의된 규칙과 정책에 대한 적합성 평가
- **Embedding Retrieval Reranking:** 임베딩 검색 후보 문서 재정렬, RAG 답변 전 문서 적합성 확인
- **Ontology & Wiki:** 데이터 온톨로지의 개체 간 관계 판단, 위키 중복 문서 탐지

### 실측 예시: 한국어 사이트 브라우저 조작 / Browser Use

모델이 다음 행동을 고르면 브라우저 도구가 실행합니다.
영상은 KOCW에서 '물리학'을 검색하는 실행입니다.
첫 번째 강의인 '일반물리학 및 실험(1)' 정보 페이지까지 엽니다.

![KOCW 강의 검색](https://raw.githubusercontent.com/hdatf-admin/hdatf-Decision-4B-ko-v1/main/assets/browser-kocw.gif)

실제 Chromium 브라우저에서 공개 사이트를 엽니다.
매 단계마다 누를 수 있는 곳에 번호를 표시해 화면을 찍습니다.
모델에는 이 사진과 주소, 제목, 본문 앞부분, 행동 보기를 줍니다.
보기에는 누르기, 입력, 스크롤, 뒤로 가기, 완료가 있습니다.
모델이 보기마다 확률을 내면 Playwright라는 브라우저 조작 도구가 가장 높은 확률의 행동을 실행합니다.

12월 7일(2026년), 공개 과제 목록 [korean-online-mind2web](https://huggingface.co/datasets/junyeong-nero/korean-online-mind2web)에서 고른 과제 7개를 측정했습니다.
KOCW 강의 검색 5개와 홈택스 안내 검색 2개입니다.
로그인, 결제, 개인 정보 입력은 포함하지 않았습니다.
시험용(dev) 과제 50개는 접근 제한과 이용약관, 봇 확인 화면 등의 이유로 제외했습니다.
같은 목록의 train과 test에서 과제를 골랐습니다.

성공 여부는 실행이 끝난 화면으로 판단했습니다.

- KOCW: 검색 결과의 첫 번째 강의 정보 페이지에 도달하면 성공입니다.
- 홈택스: 끝 화면 제목에 검색어가 있어야 합니다. 메인 화면과 검색 결과 화면은 성공에서 제외합니다.

모든 모델에 같은 과제와 행동 보기, 성공 기준을 적용했습니다.
실행당 최대 15단계로 제한했습니다.
각 과제를 3번씩 실행해 모델과 입력 방식별로 21번을 측정했습니다.
아래 표는 성공한 실행 수와 비율입니다.

| 모델 | 글만 | 사진과 글 |
|---|---|---|
| hdatf-Decision-4B-ko-v1 | 3/21 (14.3%) | 5/21 (23.8%) |
| Adjudex-4B v7 (학습 전 출발 모델) | 0/21 | 2/21 (9.5%) |
| torchcast-decision-4b | 0/21 | 그림 입력 미지원 |
| flymy decision-4b-v1.2 | 0/21 | 그림 입력 미지원 |

HDATF 모델에 사진과 글을 함께 준 실행의 성공은 두 과제에 집중됐습니다.
KOCW '물리학' 검색에서 3번, 홈택스 '연말정산' 검색에서 2번 성공했습니다.
나머지 KOCW 과제 4개는 검색 후 강의 정보 페이지에 도달하지 못했습니다.
도중에 완료를 고르거나 스크롤을 반복했습니다.
사진만 준 HDATF 모델은 21번 모두 실패했습니다.

HDATF 모델의 단계당 평균 판단 시간은 사진과 글을 줄 때 221ms였습니다.
글만 줄 때는 110ms였습니다.
B200 GPU의 1/7 분할 인스턴스를 다른 시연과 함께 사용한 값입니다.
이 시간은 모델의 판단 시간이며, 페이지가 열리는 시간까지 포함한 전체 작업 시간과는 구분됩니다.

측정 범위는 사이트 2곳의 과제 7개입니다.
간단한 검색 과제에서도 성공률이 낮았습니다.
성공 기준은 HDATF가 정했으며, 도착 화면을 기준으로 판단했습니다.
과제에서 요구한 정보 확인 전체를 평가하는 데에는 한계가 있습니다.
다른 사이트나 복잡한 작업에서의 성능은 이 결과로 판단하기 어렵습니다.
브라우저 조작 코드는 모델 외부에서 실행하므로 실제 사용에도 별도 도구가 필요합니다.

The model selects browser actions from screenshots and text, and Playwright executes them; the video shows a KOCW physics search followed by opening the first course's information page. On December 7, 2026, 7 tasks from korean-online-mind2web were each run 3 times with the same action options, a 15-step limit and destination-based success rules: the first course's information page for KOCW, or a page whose title contains the search term, excluding home and search-results pages, for Hometax. With screenshots and text, HDATF succeeded in 5 of 21 runs (23.8%), compared with 2 of 21 (9.5%) for its starting model, Adjudex-4B v7. HDATF defined the success rules, and the small task set and low success rate limit what these results establish about broader browser use. Browser execution requires separate tooling.

### 실측 예시: 데이터 온톨로지, 위키, 임베딩 검색

한국어 결정 시험의 검색 영역(MIRACL 한국어) 점수는 학습 시작 모델 56.74에서 67.92로 11.18 올랐습니다.

아래는 공장 설비 예시 문장 7개를 본 모델에 직접 입력해 받은 확률입니다. 평가 문항이 아니라 직접 만든 예시이며, 2026-12-04에 측정했습니다.

| 활용 | 입력 | 모델이 고른 답 |
|---|---|---|
| 검색 결과 재정렬 | "압출기 온도가 기준보다 높을 때 어떻게 해야 하나요?"에 맞는 문서(후보 4개) | 온도 이상 대응 문서 0.932, 정기 점검 0.029, 센서 교체 0.022, 사출기 금형 온도 0.016 |
| 문서 적합성 확인 | 온도 이상 대응 문서로 답할 수 있는가 | 예 0.860 |
| 문서 적합성 확인 | 사출기 금형 온도 문서로 답할 수 있는가 | 아니오 0.935 |
| 온톨로지 관계 | 'TT-301'(배럴에 붙은 온도 센서)과 '압출기 3호기' | 부분 0.771 |
| 온톨로지 관계 | '압출기 3호기'와 '단축 압출기' | 종류 0.778 |
| 위키 중복 문서 | '압출기 3호기' 문서와 'EXT-03' 문서(같은 설비) | 예 0.904 |
| 위키 중복 문서 | '압출기 3호기' 문서와 '사출기 5호기' 문서 | 아니오 0.947 |

검색 결과 재정렬과 문서 적합성 확인은 [`examples/rerank.py`](examples/rerank.py)에 함수로 구현되어 있습니다.

## 7. 라이선스 및 고지 / License & Notices

본 모델은 Apache License 2.0에 따라 배포하며, 저장소에 `LICENSE` 및 `NOTICE` 파일을 제공합니다.

학습 시작 모델인 Adjudex-4B v7의 기존 `NOTICE` 원문을 유지합니다.

Qwen, Perplexity 및 Adjudex 관련 명칭은 모델의 기술적 계보와 출처를 명시하기 위한 것이며, 해당 개발 주체와의 공식적인 제휴, 후원 또는 보증 관계를 의미하지 않습니다.

각 학습 데이터셋에는 앞서 명시한 개별 라이선스가 적용됩니다.

학습 데이터의 라이선스가 학습된 모델 가중치에 적용되는지에 대해서는 해당 라이선스 원문에 명시적인 규정이 없습니다.

HDATF는 본 모델이 자유 형식의 텍스트를 생성하지 않고 선택지에 대한 확률을 반환하는 구조와 학습 방식 등을 고려하여, 모델 가중치를 학습 데이터의 변형물로 간주하지 않는 입장을 취하고 있습니다.

다만, 이는 개발 주체의 해석이며 법률적 판단이나 공식적인 법률 자문을 구성하지 않습니다.

## 8. 개발 및 연구 지원 / Development & Acknowledgements

**Developed by HDATF · LabChin**

본 모델은 HDATF(현대에이티에프)의 AI 연구 조직 LabChin에서 개발했습니다.

공개 모델과 데이터셋, 평가 프레임워크의 개발에 기여한 오픈소스 연구 커뮤니티에 감사드립니다.

## 9. 인용 / Citation

본 모델이나 공개 평가 결과를 연구 및 개발에 활용하는 경우 다음 형식으로 인용해 주십시오.

```bibtex
@misc{hdatf2026decision4bko,
  title        = {hdatf-Decision-4B-ko-v1: A Korean Decision Model},
  author       = {{HDATF}},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1}},
  note         = {Code and evaluation files available at
                  https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1}
}
```

## 자주 묻는 질문 / FAQ

**이 모델은 그림을 입력으로 받나요?**

받습니다. 요청 하나에 PNG, JPEG, WEBP 그림을 최대 4장까지 글과 함께 넣을 수 있습니다. 그림 인코더는 바탕 모델인 Adjudex-4B v7의 인코더를 변경하지 않고 사용했습니다. 공개 그림 시험 점수는 아직 측정하지 않았습니다. 브라우저 조작 측정에서는 과제 7개를 총 21번 실행했고, 화면 사진과 글을 함께 입력했을 때 5번 성공했습니다.

**글로벌 Decision Index 점수는 몇 점인가요?**

Decision Index 0.3 공개 문항에서 67.63점을 받았습니다(2026-12-09 채점, complete: true). 결과 파일은 Hugging Face dataset Hdatf/decision-index-results에 있습니다. 순위표 반영은 PR #617로 요청했으며, 현재 기다리고 있습니다. 바탕 모델인 Adjudex-4B v7의 공개 점수는 68.01점입니다.

**context 길이는 얼마인가요?**

config의 위치 한도는 262,144 token입니다. 함께 제공하는 서빙 코드는 질문 하나에 최대 8,192 token까지 받으며, 한도를 넘으면 입력을 자르지 않고 거절합니다. 한국어 학습에는 3,072 token 이하의 입력을 사용했습니다.

**license와 실행 방법은 무엇인가요?**

Apache 2.0입니다. Hugging Face에서 BF16 가중치(약 9.1GB)를 받아 함께 제공되는 서빙 코드로 직접 실행합니다. CUDA GPU 사용을 권장합니다.

**pplx-decider-flash-v1.2와 무엇이 다른가요?**

두 모델 모두 Qwen3.5-4B 기반 결정 모델이며, Apache 2.0 라이선스를 따르고 글과 그림을 입력으로 받습니다. Decision Index 0.3 공개 점수는 이 모델이 67.63점, pplx-decider-flash-v1.2가 60.06점입니다. 순위표에는 60.06점으로 표시되지만, 모델 카드에는 60.05점으로 기재돼 있습니다. pplx-decider-flash-v1.2의 모델 카드에는 Vision Decision Index 0.3 공개 점수 72.53점이 있습니다. 이 모델의 그림 시험 점수는 아직 없습니다. pplx-decider-flash-v1.2는 한 요청에 포함된 여러 질문을 한 번에 처리하고, 최대 262,144 token을 입력받습니다. 학습에 쓴 입력은 약 32k token까지입니다. 이 모델은 한국어 판단 시험인 Korean Jev Decision Index에서 72.02점을 받았습니다. HDATF는 pplx-decider-flash-v1.2를 이 시험으로 재지 않았습니다.

**다른 모델과 같은 시험으로 견줄 수 있나요?**

견줄 수 있습니다. Hugging Face 공식 벤치마크 Typed Decisions에서 정확도 0.6905를 받았습니다(test 2,000결정). 시험 운영자가 재채점해 같은 값을 확인했습니다. 시험 카드의 zero-shot 표에서는 50개 중 33위입니다. Decision Index 0.3 공개 문항에서는 67.63점을 받았으며, 순위표 반영을 신청한 상태입니다.

**양자화 판(GGUF, 4bit, 8bit)이 있나요?**

없습니다. BF16 가중치(약 9.1GB)만 공개했으며, 양자화했을 때의 점수와 추론 GPU 메모리는 측정 전입니다. 같은 Qwen3.5-4B 기반의 pplx-decider-flash-v1.2는 Perplexity에서 Q8_0 GGUF 판(5.16GB)을 별도로 공개했습니다.

### FAQ (English)

**Does the model take images as input?**

Yes. A request can include up to 4 images (PNG, JPEG, WEBP) together with text. The image encoder is the unchanged encoder of the base model Adjudex-4B v7. A public vision benchmark score has not been measured yet. In a browser-use measurement (7 tasks, 21 runs), the model succeeded in 5 of 21 runs when given screenshots and text.

**What is its global Decision Index score?**

67.63 on the Decision Index 0.3 public suite (scored on 2026-12-09, `complete: true`). The result files are in the Hugging Face dataset Hdatf/decision-index-results. A leaderboard listing was requested in PR #617 and is pending. The base model Adjudex-4B v7 scores 68.01 on the same public suite.

**What is the context length?**

The config's position limit is 262,144 tokens. The bundled serving code accepts up to 8,192 tokens per question and rejects longer inputs without truncating them. Korean training used inputs of up to 3,072 tokens.

**What is the license, and how do I run it?**

Apache 2.0. Download the BF16 weights (about 9.1 GB) from Hugging Face and run them with the bundled serving code. A CUDA GPU is recommended. There is no Hugging Face hosted inference for this model.

**How does it differ from pplx-decider-flash-v1.2?**

Both are Qwen3.5-4B-based decision models under Apache 2.0 that accept text and images. On the Decision Index 0.3 public suite, this model scores 67.63 and pplx-decider-flash-v1.2 scores 60.06 on the leaderboard (60.05 on its model card). The pplx-decider-flash-v1.2 card reports 72.53 on the Vision Decision Index 0.3 public suite; this model has no vision benchmark score yet. pplx-decider-flash-v1.2 reads all questions of a request together and accepts up to 262,144 tokens (trained on inputs of up to about 32k tokens). This model scored 72.02 on the Korean Jev Decision Index; HDATF has not run pplx-decider-flash-v1.2 on that benchmark.

**Can it be compared with other models on the same benchmarks?**

Yes. On the official Hugging Face benchmark Typed Decisions it scored 0.6905 accuracy (test split, 2,000 decisions), and the benchmark maintainer rescored the predictions and got the same values; it is #33 of 50 in the zero-shot table. On the Decision Index 0.3 public suite it scored 67.63, and its leaderboard listing has been requested.

**Is there a quantized release (GGUF, 4-bit, 8-bit)?**

No. Only BF16 weights (about 9.1 GB) are published; scores after quantization and inference GPU memory are not measured yet. pplx-decider-flash-v1.2, built on the same Qwen3.5-4B, has a separate Q8_0 GGUF release (5.16 GB) from Perplexity.

---

**HDATF · LabChin**

[Hugging Face](https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1) · [GitHub](https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1) · Apache License 2.0
