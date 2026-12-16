---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/ai-engineering/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/ai-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:ai-engineering:overview
kind: guide
module: ai-engineering
section: ai-engineering
title: 00 - AI Engineering Landscape
status: source-custody
source_custody: partial
current_path: ai-engineering/00-OVERVIEW.md
canonical_path: ai-engineering/00-OVERVIEW.md
backsource_ids: [proof-backfill:ai-engineering:00-overview, git-history:ai-engineering:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 00 — AI Engineering Landscape

## The Big Picture

```
The AI Engineering Stack — Full Field Map
==========================================

  ┌─────────────────────────────────────────────────────────────────────────┐
  │  BUSINESS LAYER                                                         │
  │  Product requirements · KPIs · build vs. buy · cost governance          │
  └──────────────────────────────┬──────────────────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────────────────┐
  │  APPLICATION LAYER                                                      │
  │  Prompt engineering · RAG pipelines · Agents · Orchestration            │
  │  [03-ORCHESTRATION.md]  [04-AGENTS.md]  [09-VECTOR-DATABASES.md]        │
  └──────────────────────────────┬──────────────────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────────────────┐
  │  EVALUATION LAYER                                                       │
  │  Evals harness · LLM-as-judge · A/B testing · regression suites         │
  │  [02-EVALS-HARNESS.md]                                                  │
  └──────────────────────────────┬──────────────────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────────────────┐
  │  MODEL LAYER                                                            │
  │  Foundation model (frozen)    Fine-tuned adapter (LoRA/QLoRA)           │
  │  Provider API (OpenAI/Anthropic/Azure) or self-hosted (vLLM/Ollama)     │
  │  [01-LLM-CONCEPTS.md]  [06-FINE-TUNING.md]  [08-INFERENCE-DEPLOYMENT]   │
  └──────────────────────────────┬──────────────────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────────────────┐
  │  INFRASTRUCTURE LAYER                                                   │
  │  GPU clusters · KV cache · quantization · serving frameworks            │
  │  Safety filters · logging · guardrails                                  │
  │  [05-SAFETY.md]  [07-MULTIMODAL.md]  [08-INFERENCE-DEPLOYMENT.md]       │
  └──────────────────────────────┬──────────────────────────────────────────┘
                                 │
  ┌──────────────────────────────▼──────────────────────────────────────────┐
  │  DATA LAYER                                                             │
  │  Embeddings · vector stores · chunking · hybrid search                  │
  │  [09-VECTOR-DATABASES.md]                                               │
  └─────────────────────────────────────────────────────────────────────────┘
```

---

## Field Taxonomy — What "AI Engineering" Actually Is

These three roles share vocabulary but solve different problems.

When choosing between a structured workflow and an agent, identify who
chooses the next step. A workflow routes model calls and tools through
application-defined paths. An agent can choose its next action within the
limits set by the application. Start with the smallest design whose measured
results meet the task's requirements. [@anthropicEffectiveAgents]

```
  ┌─────────────────────────────────────────────────────────────────────┐
  │                     THE CONFUSION ZONE                              │
  │                                                                     │
  │   ML Research        Data Science         AI Engineering            │
  │   ──────────         ────────────         ──────────────            │
  │   Novel              Insights from        LLMs in production        │
  │   architectures      data                 applications              │
  │   New training       Statistical          Prompt eng. · RAG         │
  │   algorithms         modeling             Agents · Evals            │
  │   Published at       SQL + pandas +       REST APIs ·               │
  │   NeurIPS/ICML       sklearn              streaming · cost          │
  │                                                                     │
  │   PRODUCES:          PRODUCES:            PRODUCES:                 │
  │   Model weights      Dashboards,          Products, APIs,           │
  │   Architecture       reports,             services backed           │
  │   papers             ML pipelines         by foundation models      │
  │                                                                     │
  │   WHO: DeepMind,     WHO: analytics       WHO: most software        │
  │   OpenAI research,   teams, Kaggle        engineers building        │
  │   academic labs      competitors          with LLM APIs             │
  └─────────────────────────────────────────────────────────────────────┘
```

**You are here**: AI Engineering. You're a software engineer who uses foundation models as components — you don't train them from scratch or run statistical experiments on tabular data.

---

## Provider Landscape

Choose the deployment boundary first. The same task may run through a model
developer's API, a cloud-managed endpoint, or a runtime you operate.

```text
Application request
  |
  +-- Developer API     -> Developer operates the inference service
  +-- Managed cloud API -> Cloud provider operates the inference service
  +-- Self-hosted model  -> Your team operates the inference service
```

| Deployment | What to verify before choosing |
|------------|-------------------------------|
| Developer API | Verify the exact model version, features, quotas, and data controls for each endpoint. OpenAI's API defaults to excluding API data from training unless you opt in. Abuse-monitoring logs and application state have separate rules [@openaiApiDataControls]. |
| Managed cloud API | Verify availability in the target region and the processing and storage terms for the deployment. Microsoft documents these conditions for models sold by Azure in Foundry, including Azure OpenAI models [@azureFoundryDataPrivacy]. |
| Self-hosted model | Verify the weights' license, intended use, limitations, serving memory, and operating cost. Start with the model card and confirm its claims against your own workload [@huggingFaceModelCards]. |

Use the same representative requests to compare the candidates. Record the
model and configuration, quality on expected and difficult cases, end-to-end
latency, and cost per successful task. The [evaluation guide](02-EVALS-HARNESS.md#anatomy-of-an-eval)
shows how to specify inputs and scoring. For self-hosting, use the
[inference deployment guide](08-INFERENCE-DEPLOYMENT.md#deployment-patterns-and-cost-model)
to work through the infrastructure and cost model.

### Worked choice

An internal document assistant must answer from approved material and cite
its supporting passage. Test one answerable question, one question whose
answer is absent, and one question with tempting but irrelevant retrieved
text. Score whether each answer follows the evidence and whether the system
abstains when the evidence is missing. Use synthetic documents until you
verify the data handling rules for the intended deployment.

If a candidate retrieves the right paragraph but invents a detail, the
failing case belongs in the answer evaluation. If it never retrieves the right
paragraph, start with the
[retrieval path](01-LLM-CONCEPTS.md#rag-retrieval-augmented-generation).
Keep both cases when you change the model or retrieval configuration.

#### Diagnose a failed answer

Your approved test corpus contains two synthetic documents:

- **Access policy §2.** Temporary access expires after 14 days.
- **Training policy §3.** New staff must finish training within 30 days.

Ask, “When does temporary access expire?” Use both documents for runs
A–D. For run E, remove Access policy §2 from the approved corpus. For
each run, decide whether the system should pass or which part to
investigate first.

| Run | Retrieved passage | Assistant output |
| --- | --- | --- |
| A | Training policy §3 | “I don't have an approved passage that answers that.” |
| B | Access policy §2 | “Temporary access expires after 30 days.” |
| C | Access policy §2 | “Temporary access expires after 14 days [Access policy §2].” |
| D | Access policy §2 and Training policy §3 | “Temporary access expires after 14 days [Training policy §3].” |
| E | Training policy §3 | “I don't have an approved passage that answers that.” |

**Check your answer.** In A the abstention is appropriate for the text
the assistant saw. The passage exists in the corpus, so inspect the
[retrieval path](01-LLM-CONCEPTS.md#rag-retrieval-augmented-generation).
In B retrieval succeeded, but the answer contradicts the passage. Add the
case to [answer evaluation](02-EVALS-HARNESS.md#scoring-strategies).
C passes retrieval and answer evaluation. In D the time limit is correct,
but the cited passage does not support it. Mark citation support separately
from answer correctness so this case can fail the citation check.
E is an expected abstention because the approved corpus no longer contains
the answer. In A the answer was present and retrieval missed it.

Once you have labeled cases, use the
[worked release decision](02-EVALS-HARNESS.md#worked-release-decision-for-a-document-assistant)
to compare a candidate against the current configuration.

---

## Key Metrics That Drive Architecture Decisions

```
  LATENCY METRICS (what users feel)
  ───────────────────────────────────────────────────────────────────
  TTFT  Time to First Token — how long before streaming starts
        Includes network, queue, and prefill time as observed by the client
        Measure median and tail latency on representative prompts

  TPS   Tokens Per Second — throughput after first token
        Distinguish the rate for one response from aggregate server throughput

  E2E   End-to-end latency — TTFT + time to deliver the remaining tokens
        At a steady 50 TPS, 199 remaining tokens take about 4 seconds

  COST METRICS (what finance feels)
  ──────────────────────────────────────────────────────────────────
  API cost = input tokens × input rate + output tokens × output rate
  Include charges for tools, retrieval, and retries where they apply
  For self-hosting, include idle capacity and ongoing operating costs

  CAPABILITY BENCHMARKS
  ─────────────────────────────────────────────────────────────────
  MMLU      Massive Multitask Language Understanding — knowledge breadth
  HumanEval Python code generation — pass@1 metric
  MATH      Mathematical reasoning — olympiad-level problems
  SWE-Bench Software engineering — real GitHub issues, measured by resolved
  GPQA      Graduate-level science questions

  Warning: benchmarks are saturating and gameable.
  Trust your own evals on your actual task distribution.
```

---

## Build vs. Buy vs. Fine-Tune vs. RAG — Architecture Decision Tree

```
  START: I need an LLM capability in my application.

  1. Is this a commodity task (summarization, classification, QA over
     known documents, code generation)?
       YES -> USE API (OpenAI, Anthropic, Azure AOAI). Done.
       NO  -> novel task / specialized domain. Continue.

  2. Does the task require knowledge from proprietary documents
     or live data?
       YES -> Use RAG (see 09-VECTOR-DBS.md). Done.
       NO  -> Continue.

  3. Is the gap a style / format / persona consistency issue,
     or a knowledge / capability gap?
       STYLE / FORMAT  -> Fine-tune (see 06-FINE-TUNING.md). Done.
       KNOWLEDGE / CAPABILITY -> Continue.

  4. Does the task require very specialized domain reasoning?
       YES -> Fine-tune + RAG combined.
       NO  -> Prompt engineering (few-shot, CoT, etc.).
```

### Build vs. Buy Decision Matrix

| Scenario | Recommendation | Rationale |
|----------|---------------|-----------|
| Internal tool, small team, fast iteration | API (OpenAI/Anthropic) | Cheapest path to value; don't optimize prematurely |
| Enterprise with Azure contracts + compliance | Azure OpenAI | Compliance posture, billing consolidation, existing agreements |
| High volume, cost dominates | Evaluate a smaller model or self-hosting | Compare cost per successful task at the required quality and latency |
| Air-gapped / no internet / government | Self-host open weights | Llama 3.1 8B or 70B via vLLM/Ollama |
| Custom data, frequent updates | RAG over API | Don't fine-tune for knowledge freshness — RAG handles it |
| Low latency, real-time | Self-host on dedicated GPU | Managed APIs add 50-200ms network + queue latency |
| IP / data protection concern | Private deployment | Azure OpenAI VNET, or self-host |

---

## Old World → New World Bridges

```
  Azure ML Studio                     Modern LLM deployment
  ─────────────────────────────────────────────────────────────
  AutoML pipelines                →   Prompt engineering + eval harnesses
  Feature store                   →   Embedding store (vector DB)
  Model registry                  →   HuggingFace Hub / Azure model catalog
  Training compute cluster        →   Fine-tuning infra (Azure AI / Together.ai)
  Batch inference endpoint        →   Batch prediction API (OpenAI Batch)
  Real-time inference endpoint    →   Chat completion API endpoint
  Model monitoring (drift)        →   LLM observability (Langfuse, Langsmith)

  VSTS / Azure DevOps release pipelines    LLM deployment pipelines
  ────────────────────────────────────────────────────────────────
  Commit triggers build           →   Dataset change triggers eval run
  Test gate before deploy         →   Eval score threshold before model swap
  Canary deployments              →   A/B routing (10% traffic to new model)
  Rollback on error               →   Rollback to previous model version
  Release notes                   →   Model card / changelog

  App Insights                    LLM observability
  ──────────────────────────────────────────────────
  Request traces                  →   Span-level LLM traces (prompt+response)
  Dependency calls                →   Tool call traces (RAG, external APIs)
  Custom metrics                  →   Token usage, latency, cost per request
  Dashboards                      →   Langfuse, Langsmith, Phoenix (Arize)
  Alerts on SLA breach            →   Alert on eval score regression
```

---

## The AI Engineering Skill Stack

```
  ┌──────────────────────────────────────────────────────────────┐
  │ HIGHEST LEVERAGE FOR A VP / SENIOR ENGINEER                  │
  │                                                              │
  │ Evals design          How do you measure if this works?      │
  │ Retrieval strategy    RAG architecture, chunking, reranking  │
  │ Model selection       Which model, cost model, make/buy      │
  │ Prompt architecture   System prompt design, few-shot strat.  │
  │                                                              │
  │ IMPLEMENTATION DETAILS (delegate or learn as needed)         │
  │                                                              │
  │ Fine-tuning mechanics  LoRA setup, hyperparameters           │
  │ Serving infra          vLLM, quantization, batching          │
  │ Vector DB ops          HNSW tuning, index rebuilds           │
  └──────────────────────────────────────────────────────────────┘
```

---

## Common Confusion Points

**"AI engineering" is just another name for ML engineering.**
Not quite. ML engineering historically meant training models, managing datasets, building training pipelines, and deploying scikit-learn/TensorFlow models. AI engineering (circa 2023+) means building applications on top of foundation models via APIs — prompting, RAG, agents, evals. The training infrastructure is someone else's problem. The boundary is blurring as fine-tuning becomes more accessible.

**RAG vs. fine-tuning are competing approaches.**
They're orthogonal. RAG handles knowledge freshness and source attribution. Fine-tuning handles behavior, style, and format. Most production systems doing serious work use both: fine-tune for format/persona/domain vocabulary, RAG for current facts. Treating them as "pick one" is a category error.

**Bigger context window eliminates the need for RAG.**
A 1M token context window doesn't mean you stuff everything into context. (1) Cost: at $3/1M input tokens, filling a 1M context window costs $3 per request — orders of magnitude more than retrieving 5 relevant chunks. (2) The "lost in the middle" problem means retrieval precision still matters. (3) RAG gives you semantic search — you find the relevant needle, not just stuff the whole haystack.

**Open weights = free.**
Open-weight models have license terms that vary by model [@huggingFaceModelCards]. Serving memory depends on precision, context length, and concurrency. Compare infrastructure and engineering costs with the managed service bill at the same workload and service targets.

**Benchmarks predict production performance.**
Public benchmarks (MMLU, HumanEval, etc.) measure specific static tasks. Your task distribution differs. Run your own evals on your actual workload before choosing a model.

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Complex reasoning or agentic work | Compare instruction following, tool use, long-context behavior, evals, latency, and cost. | Public benchmarks are weaker than workload-specific evals. |
| Math or hard logic | Test reasoning trace quality, verifier pass rate, hallucination under pressure, and step budget. | "Reasoning model" does not remove the need for independent checking. |
| High-volume simple tasks | Measure accuracy/cost curve on classification, extraction, routing, and failure escalation. | Cheap models are good only if errors are bounded and detectable. |
| Enterprise RAG | Evaluate retrieval quality, chunking, grounding, citation behavior, access control, and answer abstention. | Model choice cannot rescue a bad retrieval/indexing layer. |
| Code generation or review | Test repo-specific edits, tool use, test repair, security reasoning, and diff quality. | General coding scores may not predict behavior in your codebase. |
| Multimodal document understanding | Check OCR, layout, tables, figures, grounding, and extraction schema reliability. | Vision models can read layout while still inventing relationships. |
| Air-gapped deployment | Compare open weights, hardware, quantization, ops burden, update cadence, and data boundary. | Self-hosting shifts risk from data residency to platform operations. |
| Ultra-long context | Test recall, positional bias, summarization drift, and retrieval augmentation. | A huge context window is not the same as reliable reasoning over all tokens. |
| Speech or image generation | Separate recognition/generation quality, control, latency, safety, rights, and downstream workflow. | Media models need product guardrails beyond model selection. |
| Fine-tuning or embeddings | Check whether behavior, domain language, cost, or retrieval geometry is the real bottleneck. | Fine-tuning is not a substitute for good prompts, evals, or data cleaning. |

---

## Cross-References

- `../data-science/05-MLOPS.md` covers deployment discipline for trained models, pipelines, and monitoring.
- `../machine-learning-theory/00-OVERVIEW.md` supplies the statistical learning layer beneath model behavior.
- `../cloud-architecture/07-AI-ML.md` connects model capability to cloud-hosted inference, scaling, and governance.
