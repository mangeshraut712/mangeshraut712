<!-- Profile README · Apple-clean · charcoal on #f5f5f7 / near-black · Nov 2026 -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-dark.svg?v=2026120623" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-light.svg?v=2026120623" />
    <img alt="Mangesh Raut — Software Engineer" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-dark.svg?v=2026120623" />
  </picture>
</p>

I’m Mangesh Raut, a software engineer. I turn bugs people can describe into tests maintainers can run, and I build tools that help the next contributor do the same.

### Featured work

- **Mangesh’s Merge Guide:** Check issue assignments, linked PRs, and earlier offers to help before starting an open-source fix. [Install or try a worked example](https://github.com/mangeshraut712/mangeshs-merge-guide#start-here).
- **Speech detection you can benchmark:** My voice activity detector scored **0.954 F1 on clean audio** and **0.774 F1 on the synthetic noisy set**, with about **19 ms p95 processing per 30 ms frame**. These are benchmark results, not production guarantees. [Run the benchmark and read the limitations](https://github.com/mangeshraut712/ai-ml-portfolio/blob/42347049e9d68ba79e8a052d10b8ebd2e906690a/labs/vad/MODEL_CARD.md#reproduce).

### Two fixes I shipped upstream

- **A keyboard bug in IBM Carbon.** Pressing Enter or Escape could leave a date picker unable to reopen. I fixed the calendar state and tested that clicking the input reopened it after either key. [Read the case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/carbon-datepicker.html) · [Merged fix](https://github.com/carbon-design-system/carbon/pull/24019)
- **A timing bug in an AWS Labs test.** A slow test run could make a valid audit slot look expired. I moved timestamp creation from test collection to execution and verified all 119 audit-handler tests. [Read the case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/aws-audit-clock.html) · [Merged fix](https://github.com/awslabs/visual-asset-management-system/pull/1822)

**Open to software engineering roles in Pune, Philadelphia, or remote.** [Email me](mailto:mbr63drexel@gmail.com)

<p align="center">
  <a href="https://mangeshraut712.github.io/mangeshrautarchive/"><img src="https://img.shields.io/badge/Portfolio-0071E3?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/mangeshraut71298/"><img src="https://img.shields.io/badge/LinkedIn-0071E3?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://www.instagram.com/mangesh_d_charming_guy/"><img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" /></a>
  <a href="https://wa.me/917276819090"><img src="https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp" /></a>
  <a href="https://x.com/mrcommando712"><img src="https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
  <a href="mailto:mbr63drexel@gmail.com"><img src="https://img.shields.io/badge/Email-1D1D1F?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

<p align="center">
  <a href="https://github.com/sponsors/mangeshraut712"><img src="https://img.shields.io/badge/GitHub-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="GitHub Sponsors" /></a>
  <a href="https://buy.stripe.com/14A3cufGUgcV5ePfuA14401"><img src="https://img.shields.io/badge/Stripe-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Stripe" /></a>
  <a href="https://www.paypal.com/ncp/payment/LXNHJ5SUGNP82"><img src="https://img.shields.io/badge/PayPal-0071E3?style=for-the-badge&logo=paypal&logoColor=white" alt="PayPal" /></a>
  <a href="https://www.buymeacoffee.com/mangeshraut"><img src="https://img.shields.io/badge/Coffee-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee" /></a>
</p>

---

### Open-source tools you can use

| What you want to do | Project |
| --- | --- |
| Check whether an upstream issue is claimed before starting a contribution. | [mangeshs-merge-guide](https://github.com/mangeshraut712/mangeshs-merge-guide#readme) |
| Straighten a photographed document in a browser, or run the Python scanner locally. | [document-scanner-cv](https://github.com/mangeshraut712/document-scanner-cv#readme) |
| Build a private workflow report from local Codex sessions. | [codex-insights](https://github.com/mangeshraut712/codex-insights#readme) |
| Start a self-hosted API with scoped keys, quotas and idempotent writes. | [forge-api-platform](https://github.com/mangeshraut712/forge-api-platform#readme) |
| Investigate a failed GitHub Actions run and compare it with earlier failures. | [actions-nurse](https://github.com/mangeshraut712/actions-nurse#readme) |
| Trace what survives of an abandoned repository or website using archived snapshots. | [gravekeeper](https://github.com/mangeshraut712/gravekeeper#readme) |

### Selected engineering impact

#### Google · ADK-Go — Replay code and output across model providers

Gemini histories containing executable code or its output failed during conversion to OpenAI requests. I converted both parts to labeled text and kept their order alongside text and images. Payload tests cover Chat Completions and Responses, including empty code and mixed media. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/adk-go-history.html) · [Merged PR #1956](https://github.com/google/adk-go/pull/1956) · [Chat Completions tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/completions/request_test.go) · [Responses tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/responses/request_test.go).

#### Microsoft · Semantic Kernel — Validate the path the HTTP client will request

The URL allowlist and the HTTP client could interpret the same path differently. I aligned validation with path normalization. Runner tests check that rejected destinations trigger neither authentication nor an outbound request, and validator tests cover allowed paths. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/semantic-kernel-url-policy.html) · [Merged PR #14668](https://github.com/microsoft/semantic-kernel/pull/14668) · [Validator tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_server_url_validator.py) · [Runner tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_openapi_runner.py).

#### AWS Labs · PostgreSQL MCP — Keep database connections on the serving event loop

Startup validation could create a pool on a temporary event loop. The first query could then inherit connections tied to a closed loop. I moved validation and cleanup into the server lifespan. Tests with database doubles exercise the first query after startup and shutdown when a connection stalls. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/postgres-mcp-event-loop.html) · [Merged PR #4846](https://github.com/awslabs/mcp/pull/4846) · [Regression tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_server_error_handling.py) · [Cleanup tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_db_connection_map.py).

#### IBM · Alchemy Logging — Keep concurrent Go logs aligned

Log columns shifted when a goroutine ID gained a digit. I padded the header to the widest ID seen so far and updated that width atomically. Tests check the emitted header as ID widths grow and shrink, and verify that resetting the logger clears the width. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/alchemy-go-log-headers.html) · [Merged PR #807](https://github.com/IBM/alchemy-logging/pull/807) · [Regression tests](https://github.com/IBM/alchemy-logging/blob/c22f4d658b2eaa96654a2508cdd0fd8b039d68ca/src/go/alog/alog_test.go).

#### Salesforce · AgentScript — Preserve the handoff after an action

The compiler silently dropped a bare topic transition after a tool action. I added handling for that statement so compiled output updates the next topic and emits the handoff. Compiler tests assert both pieces of output. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/agentscript-topic-handoff.html) · [Merged PR #106](https://github.com/salesforce/agentscript/pull/106) · [Conditionals tests](https://github.com/salesforce/agentscript/blob/22fc597122db8c0bfc5f5e5e6d1f91645080c26f/packages/compiler/test/conditionals.test.ts).

---

### Engineering portfolio

| Project | What it proves | Guardrails | Proof |
| --- | --- | --- | --- |
| [**ai-ml-portfolio**](https://github.com/mangeshraut712/ai-ml-portfolio) — speech VAD + RAG eval + NumPy ML from scratch | Measured VAD F1 gates (real audio + synthetic labels). Offline RAG/LLM eval with retrieval metrics; CI uses **stub** providers | Acceptance gate fails CI below fixed thresholds; eval falls back to stubs when keys are missing | [MODEL_CARD](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/vad/MODEL_CARD.md) · [RESULTS](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/RESULTS.md) |
| [**agent-console · Incident Desk**](https://github.com/mangeshraut712/agent-console) — seeded on-call investigation + protocol console | Labelled, key-free replay of Northwind incidents; planner/tool trace, verdict and seed-based scorecard | Live-capable Nemotron planner via Nebius (**not executed**); telemetry stays seeded. Original WebSocket reorder/dedupe and `RESUME` console retained | [Agent implementation](https://github.com/mangeshraut712/agent-console/tree/main/src/agent) · [Protocol decisions](https://github.com/mangeshraut712/agent-console/blob/main/DECISIONS.md) · [Pages replay demo](https://mangeshraut712.github.io/agent-console/) |
| [**Gravity-SaaS-Agent**](https://github.com/mangeshraut712/Gravity-SaaS-Agent) — multi-tenant agent SaaS starter | MCP-style simulated tool registry, skills scaffold, billing events, operator dashboard | Tier rate limits, Supabase RLS policies, OpenRouter retries/circuit breaker and labelled echo fallback. Channel adapters are **simulators**, not live Business API | [README](https://github.com/mangeshraut712/Gravity-SaaS-Agent#readme) · [CI](https://github.com/mangeshraut712/Gravity-SaaS-Agent/actions/workflows/ci.yml) |

---

### Engineering metrics — measured, with baselines and a failure case

VAD figures are from the [Sep 11, 2026 CI run](https://github.com/mangeshraut712/ai-ml-portfolio/actions/runs/34574401205) (batch whole-file processing, excluding warmup). RAG figures are offline stubs. [Source audit and verification limits](docs/PROFILE-AUDIT.md).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-dark.svg?v=20261102-readability" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-light.svg?v=20261102-readability" />
    <img alt="Verified engineering metrics" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-dark.svg?v=20261102-readability" />
  </picture>
</p>

| Metric | Measured | Gate / baseline | Source |
| --- | ---: | ---: | --- |
| VAD exact F1, noisy — **known failure mode** | **0.7768** | ≥ 0.75 (clean ≥ 0.92) | [challenge_pass.py](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/vad/challenge_pass.py) · [MODEL_CARD](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/vad/MODEL_CARD.md) |
| VAD soft F1 | **0.8135** | ≥ 0.78 | same |
| RAG retrieval **(offline stub)** — TF-IDF Recall@5 · MRR · nDCG@5 | **1.000 · 0.981 · 0.986** | 40 gold QA + 15 adversarial on 10 FAQ docs. BM25-fusion stub Recall@3 **0.975**. Hallucination 0.000 = stub abstaining | [RESULTS.md](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/RESULTS.md) (STUB, 2026-07-24) · [DATA_CARD](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/DATA_CARD.md) |
| Stub cost / latency matrix | Stub p95 ms and estimated $/1k queries from configured prices/token estimates | live path is `EVAL_LIVE=1`; CI forces `EVAL_LIVE=0` (stub) | same RESULTS.md |
| CI labs + VAD acceptance gate | green | — | [Sep 11, 2026](https://github.com/mangeshraut712/ai-ml-portfolio/actions/runs/34574401205) |

---

### Open-source contributions

```text
178 / 150  ████████████████████  118.7%
```

As of **December 7, 2026 (IST)**, GitHub records **178 public external merges**, including **125 company-allowlist merges**, surpassing the **150-merge goal**. [Evidence and scope](data/oss-scoreboard.json).

[Salesforce Evalon #28](https://github.com/salesforce/evalon/pull/28) records remote-agent responses under the configured participant, preventing mislabelled transcripts and duplicate self-history. [AWS VAMS #2113](https://github.com/awslabs/visual-asset-management-system/pull/2113) prevents double-counting hidden child links in the tree view, and [#2114](https://github.com/awslabs/visual-asset-management-system/pull/2114) preserves the metadata and attributes of files left untouched by a version revert. [Supergateway #398](https://github.com/supercorp-ai/supergateway/pull/398) updates the Node runtime shipped in the project’s Docker images from 20 to 24. Recent AWS VAMS merges preserve empty path segments in [vector indexing (#2095)](https://github.com/awslabs/visual-asset-management-system/pull/2095) and [file-search re-indexing (#2104)](https://github.com/awslabs/visual-asset-management-system/pull/2104), and use the existing [bucket-registration lookup for versioning (#2096)](https://github.com/awslabs/visual-asset-management-system/pull/2096). [AWS VAMS #2090](https://github.com/awslabs/visual-asset-management-system/pull/2090) and [#2093](https://github.com/awslabs/visual-asset-management-system/pull/2093) fix order-dependent vector-indexer tests and defer creating local files until downloads succeed. [AWS VAMS #2078](https://github.com/awslabs/visual-asset-management-system/pull/2078), fixes File Manager tests selecting a folder instead of a same-named file. [IBM Carbon #24019](https://github.com/carbon-design-system/carbon/pull/24019) fixes a date picker that would not reopen after Enter or Escape. [AWS MCP #5079](https://github.com/awslabs/mcp/pull/5079) fixes OpenAPI MCP Server setup examples so they match its stdio behavior, including a Windows JSON example that now parses. [AWS VAMS #1822](https://github.com/awslabs/visual-asset-management-system/pull/1822) fixes false test expiry after a delay between collection and execution. Other recent maintainer merges include [Intel LLVM #23734](https://github.com/intel/llvm/pull/23734) and [AWS Stickler #556](https://github.com/awslabs/stickler/pull/556).

On December 3 (IST), [Backlot #1711](https://github.com/brekkylab/backlot/pull/1711) brought issue and comment date filters closer to GitHub’s behavior for hour-only times and ISO week dates. [Backlot #1712](https://github.com/brekkylab/backlot/pull/1712) makes repository automation error responses match GitHub’s API behavior.

#### By company group and open-source organization (allowlist & ecosystem scoreboard)

On November 30, 2026 (IST), five AWS VAMS merges, one Supergateway merge, one Salesforce Evalon merge, two Backlot merges, two Vercel Streamdown merges ([#786](https://github.com/vercel/streamdown/pull/786) and [#792](https://github.com/vercel/streamdown/pull/792)), and the first [Lightning AI SDK merge (#262)](https://github.com/Lightning-AI/sdk/pull/262) brought the [verified total to 120](data/oss-scoreboard.json).

On December 1 (IST), [AWS Social Messaging Toolkit #231](https://github.com/awslabs/social-messaging-agent-runtime-toolkit/pull/231) added a Stack Detail warning for explicitly configured legacy Bedrock models. [AWS Stickler #669](https://github.com/awslabs/stickler/pull/669) fixed exact set comparison to use membership, and [#670](https://github.com/awslabs/stickler/pull/670) fixed tuple scoring inside lists. [Microsoft jbpf #136](https://github.com/microsoft/jbpf/pull/136) standardized C++ string-length calls in the LCM CLI and reverse-proxy example without changing their behavior. [AMD GAIA #9560](https://github.com/amd/gaia/pull/9560) fixes removal of attachments from cached Python agent chats. On December 5 (IST), [AWS Stickler #557](https://github.com/awslabs/stickler/pull/557) added a test-suite guard against importing Stickler from the wrong checkout. On December 6 (IST), [Backlot #1758](https://github.com/brekkylab/backlot/pull/1758) made the Jira mock apply label filters before pagination, including conditions for unlabeled issues. The company allowlist accounts for 125 merges and the wider ecosystem for 53. The 150-merge goal includes both groups.

On December 2 (IST), [AWS VAMS #2163](https://github.com/awslabs/visual-asset-management-system/pull/2163) surfaced the archive container’s refusal reason in workflow runs, and [#2159](https://github.com/awslabs/visual-asset-management-system/pull/2159) deferred create-database validation messages until the form is edited. [AWS VAMS #2162](https://github.com/awslabs/visual-asset-management-system/pull/2162) warns when in-VPC search cannot reach an external bucket in another region, and [AMD GAIA #9669](https://github.com/amd/gaia/pull/9669) makes failed feature-notice checks or saves visible in the UI. [AWS VAMS #2172](https://github.com/awslabs/visual-asset-management-system/pull/2172) removes an extra separator from the CLI version-provenance path without collapsing empty path segments. [AWS VAMS #2175](https://github.com/awslabs/visual-asset-management-system/pull/2175) stops suggesting an archive download after a ZIP job fails or is cancelled.

On December 4 (IST), [AWS VAMS #2260](https://github.com/awslabs/visual-asset-management-system/pull/2260) aligned single-file asset companion paths with the backend so viewers can find referenced files. [AWS VAMS #2253](https://github.com/awslabs/visual-asset-management-system/pull/2253) hides the multi-file viewer button when no viewer supports the full selection. [AWS VAMS #2262](https://github.com/awslabs/visual-asset-management-system/pull/2262) stops the Three.js viewer from logging cancelled loads as errors while preserving genuine load errors. [AWS VAMS #2251](https://github.com/awslabs/visual-asset-management-system/pull/2251) retries the Execute Workflow dialog download once and keeps a persistent error inside the Automation panel rather than replacing the file manager. [AWS VAMS #2296](https://github.com/awslabs/visual-asset-management-system/pull/2296) starts the resource-name read budget after building the SSM client, so a slow cold start no longer consumes the budget before the first read.

On December 3 (IST), [Microsoft SandDance #870](https://github.com/microsoft/SandDance/pull/870) let embedded callers reset saved snapshots when loading new data. [LG’s FOSSLight Util #328](https://github.com/fosslight/fosslight_util/pull/328) preserves wildcards in scanner directory exclusions without skipping similarly named files. [AWS VAMS #2249](https://github.com/awslabs/visual-asset-management-system/pull/2249) fixed a flaky Cesium image test by asserting against the presigned URL the mock actually returned. [AWS VAMS #2250](https://github.com/awslabs/visual-asset-management-system/pull/2250) replaced a timing threshold with a synchronization barrier in two S3 concurrency tests.

| Organization / Company | GitHub Owner | Merged | Scope | Repositories & Focus |
| :--- | :--- | ---: | :---: | :--- |
| [Amazon/AWS](https://github.com/awslabs/social-messaging-agent-runtime-toolkit/pull/207) | `awslabs` | 56 | Target Company | MCP, Stickler, Social Messaging Agent Runtime Toolkit & Visual Asset Management System |
| [Microsoft](https://github.com/microsoft/playwright/pull/44030) | `microsoft` | 15 | Target Company | Playwright docs, [Semantic Kernel](https://github.com/microsoft/semantic-kernel/pull/14668), [physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain/pull/2071), [WinApp CLI](https://github.com/microsoft/winappCli/pull/1258), hve-core, winget-pkgs & [jbpf](https://github.com/microsoft/jbpf/pull/136), and [SandDance embed snapshot reset](https://github.com/microsoft/SandDance/pull/870) |
| [Apple](https://github.com/apple/pkl-intellij/pull/294) | `apple` | 8 | Target Company | Pkl IntelliJ CLI runner, password-manager resources & JSON schemas |
| [Adobe](https://github.com/adobe/react-spectrum/pull/10860) | `adobe` | 6 | Target Company | React Aria / Spectrum: form validation, CheckboxGroup, ComboBox selection & locale dates |
| [NVIDIA](https://github.com/NVIDIA/cuda-python/pull/3241) | `NVIDIA` | 5 | Target Company | CUDA Python test harness & TensorRT tooling/CI integration |
| [Google](https://github.com/google/sbsim/pull/187) | `google` · `google-gemini` | 4 | Target Company | [ADK Go](https://github.com/google/adk-go/pull/1956), sbsim BUILD cleanup & [Gemini cookbook](https://github.com/google-gemini/cookbook/pull/1449) |
| [Sarvam AI](https://github.com/sarvamai/sarvam-ai-cookbook/pull/185) | `sarvamai` | 2 | Target Company | Sarvam AI Cookbook CI workflows & example execution |
| [Salesforce](https://github.com/salesforce/zana/pull/725) | `salesforce` | 4 | Target Company | [AgentScript](https://github.com/salesforce/agentscript/pull/106) post-action transition compiler handoff, Zana Windows npm Claude provider, [Evalon sender identity](https://github.com/salesforce/evalon/pull/28) & [Zana UTF-8 locale parity](https://github.com/salesforce/zana/pull/1016) |
| [AMD](https://github.com/amd/gaia/pull/6656) | `amd` | 11 | Target Company | GAIA memory bootstrap confidence parsing and [cached chat attachment removal](https://github.com/amd/gaia/pull/9560) and [feature downgrade notices](https://github.com/amd/gaia/pull/9668) |
| [Comcast](https://github.com/Comcast/xCOMPASS/pull/34) | `Comcast` | 2 | Target Company | xCOMPASS contributor-guide links · [Fishymetrics credential profiles from file](https://github.com/Comcast/fishymetrics/pull/192) |
| [IBM](https://github.com/IBM/javacore-analyser/pull/622) | `IBM` · `carbon-design-system` | 3 | Target Company | Alchemy Logging (Go goroutine-ID formatting), Javacore Analyser (thread link routing) & [Carbon DatePicker keyboard close](https://github.com/carbon-design-system/carbon/pull/24019) |
| [Meta](https://github.com/meta/lexical/pull/9707) | `meta` | 1 | Target Company | Lexical rich-text editor framework |
| [Moonshot AI](https://github.com/MoonshotAI/kimi-code/pull/2416) | `MoonshotAI` | 1 | Target Company | kimi-code models.dev fallback provider configuration |
| [Netflix](https://github.com/Netflix/vmaf/pull/1712) | `Netflix` | 2 | Target Company | VMAF (CLI long-opt integer parsing) & DGS codegen (Kotlin client generation) |
| [OpenAI](https://github.com/openai/codex-security/pull/754) | `openai` | 1 | Target Company | codex-security CLI error guidance & output clarity |
| [Samsung](https://github.com/Samsung/CredSweeper/pull/997) | `Samsung` | 1 | Target Company | CredSweeper credential scanner install-guide documentation |
| [Walmart](https://github.com/walmartlabs/json-to-simple-graphql-schema/pull/50) | `walmartlabs` | 2 | Target Company | JSON-to-GraphQL CLI compatibility on Node.js 22+ & [Lacinia documentation cleanup](https://github.com/walmartlabs/lacinia/pull/478) |
| [Brekkylab](https://github.com/brekkylab/backlot/pull/788) | `brekkylab` | 17 | External OSS | Backlot: media asset ingest, pipeline automation & test suites |
| [Eugenio Enko](https://github.com/eugenioenko/ttt/pull/947) | `eugenioenko` | 3 | External OSS | TTT (Terminal Text Tools): terminal stream processing & utility pipelines |
| [FINOS](https://github.com/finos/architecture-as-code/pull/3331) | `finos` | 2 | External Org | Architecture-as-Code schema validation & model export |
| [GitHub](https://github.com/github/gitignore/pull/4942) | `github` | 1 | External Org | GitHub official gitignore template definitions |
| [CapSoftware](https://github.com/CapSoftware/Cap/pull/2549) | `CapSoftware` | 1 | External Org | Cap: open-source screen recording & cross-platform audio pipeline |
| [ESPnet](https://github.com/espnet/espnet/pull/6890) | `espnet` | 1 | External Org | End-to-end speech processing toolkit documentation & build tests |
| [Maester](https://github.com/maester365/maester/pull/2392) | `maester365` | 1 | External Org | Maester Microsoft 365 security test framework |
| [OceanBase](https://github.com/oceanbase/powercontext/pull/2009) | `oceanbase` | 1 | External Org | PowerContext distributed database context management |
| [Railtown AI](https://github.com/RailtownAI/railtracks/pull/1684) | `RailtownAI` | 1 | External Org | Railtracks AI runtime monitoring & diagnostics |
| [Sentient](https://github.com/existence-master/Sentient/pull/500) | `existence-master` | 1 | External Org | Sentient autonomous agent framework coordination |
| [Intel](https://github.com/intel/dokimi/pull/705) | `intel` | 2 | External Org | Dokimi Markdown diagnostics & [LLVM SYCL C++20 header compatibility](https://github.com/intel/llvm/pull/23734) |
| [Supercorp AI](https://github.com/supercorp-ai/supergateway/pull/398) | `supercorp-ai` | 1 | External Org | Supergateway Docker runtime upgrade to Node.js 24 |
| [Vercel](https://github.com/vercel/streamdown/pull/786) | `vercel` | 2 | External Org | Streamdown table links and Node.js contributor setup |
| [Lightning AI](https://github.com/Lightning-AI/sdk/pull/262) | `Lightning-AI` | 1 | External Org | CLI startup without platform fork hooks |
| [LG](https://github.com/fosslight/fosslight_util/pull/328) | `fosslight` | 1 | Target Company | FOSSLight Scanner wildcard directory exclusions |
| [Side Hustle Hourly](https://github.com/scrapertweeter3-prog/side-hustle-hourly/pull/4) | `scrapertweeter3-prog` | 2 | External OSS | Consistent comparison reports and exit codes; reject zero total hours |
| [PQC Migration Skill](https://github.com/sujalmallick/pqc-migration-skill/pull/24) | `sujalmallick` | 1 | External OSS | Recognize additional key formats when inventorying migration candidates |
| [Datallmhub](https://github.com/datallmhub/agentflow4j-cookbook/pull/16) | `datallmhub` | 1 | External Org | AgentFlow4J Cookbook build verification on Java 17 and 21 |
| [BrigadeStack](https://github.com/escoffier-labs/brigadestack/pull/3386) | `escoffier-labs` | 3 | External Org | CLI validation and JSON diagnostics |
| [Snaglet](https://github.com/snaglet-org/snaglet/pull/150) | `snaglet-org` | 1 | External Org | Consistent literal matching in table searches |
| [Ethan-da-Tech-Wizard](https://github.com/Ethan-da-Tech-Wizard/ethan-cli-kit/pull/5) | `Ethan-da-Tech-Wizard` | 2 | External OSS | Offline telemetry tests and report output |
| [Money Redux](https://github.com/seud0nym/money-redux/pull/71) | `seud0nym` | 1 | External OSS | Repository-root commands for schema tests |
| [Prompttest and MCP Server Docs Search](https://github.com/metraflaxtech-png/prompttest/pull/20) | `metraflaxtech-png` | 5 | External OSS | Per-case timeouts, quiet reports, and [documentation search improvements](https://github.com/metraflaxtech-png/mcp-server-docs-search/pull/35) |
| [MemWhale](https://github.com/wuisabel-gif/MemWhale/pull/655) | `wuisabel-gif` | 2 | External OSS | Version consistency and integration-guide checks |
| **Total** | **43 Owners / Orgs** | **178** | **125 Goal · 53 Ext** | **65 Repositories across 178 verified merged pull requests** |

<details>
<summary><b>A. First-merge watchlist: 8 company groups</b></summary>

<br>

As of December 7, 2026 (IST), none of the 178 verified merges was under the GitHub owners represented below. A first merge counts when an upstream repository merges a public PR authored by `mangeshraut712`. The links below track review and CI separately.

| Target company group | Representative PR and next gate |
| :--- | :--- |
| **Anthropic** | [Agent SDK #1536](https://github.com/anthropics/claude-agent-sdk-python/pull/1536) — 20 client tests passed independently at current head `a013a1f`; the [hosted Test workflow](https://github.com/anthropics/claude-agent-sdk-python/actions/runs/46360304708), Lint and Security need maintainer authorization. [Python SDK #2039](https://github.com/anthropics/anthropic-sdk-python/pull/2039) is also waiting on CI authorization. [Claude Code Action #1938](https://github.com/anthropics/claude-code-action/pull/1938) is open and its [current-head CI](https://github.com/anthropics/claude-code-action/actions/runs/46386960838) needs maintainer authorization. The overlapping [#1809](https://github.com/anthropics/claude-code-action/pull/1809) remains open. |
| **Tesla** | [Fixed Containers #249](https://github.com/teslamotors/fixed-containers/pull/249) — focused local checks passed. At head `9f1098e`, GitHub reports failed [Linux](https://github.com/teslamotors/fixed-containers/actions/runs/41308585441), [Clang](https://github.com/teslamotors/fixed-containers/actions/runs/41308585503), [Windows](https://github.com/teslamotors/fixed-containers/actions/runs/41308585400) and [CodeQL](https://github.com/teslamotors/fixed-containers/actions/runs/41308585410) runs with no jobs listed; the source of the failures is unverified. [Kafka Helmsman #101](https://github.com/teslamotors/kafka-helmsman/pull/101) also awaits CI authorization. |
| **SpaceX / xAI** | [x-algorithm #265](https://github.com/xai-org/x-algorithm/pull/265) is conflict-free with two passing Socket checks and no Actions run on the current head. [X Chat SDK #78](https://github.com/xdevplatform/chat-xdk/pull/78) has CLA clearance and merges cleanly into upstream. The [current CI run](https://github.com/xdevplatform/chat-xdk/actions/runs/45585564960) needs maintainer authorization. [Cursor Priompt #31](https://github.com/anysphere/priompt/pull/31) has no reported head checks. Count these repositories under [one company group](https://x.ai/news/xai-joins-spacex), [including Cursor](https://cursor.com/en-US/blog/joining-spacex). |
| **JPMorgan Chase** | [Jupyter FS #409](https://github.com/jpmorganchase/jupyter-fs/pull/409) — feedback on per-entry network calls was addressed. The [current-head workflow](https://github.com/jpmorganchase/jupyter-fs/actions/runs/45343524537) has not run; maintainer authorization and independent review are next. |
| **Cisco** | [Ansible ND #681](https://github.com/CiscoDevNet/ansible-nd/pull/681) — [CI](https://github.com/CiscoDevNet/ansible-nd/actions/runs/46475200161) and [collection certification](https://github.com/CiscoDevNet/ansible-nd/actions/runs/46475200697) need maintainer authorization. |
| **Perplexity** | [Numbat #100](https://github.com/perplexityai/numbat/pull/100) — the Windows command fix is open; [hosted CI](https://github.com/perplexityai/numbat/actions/runs/42978937086) needs maintainer authorization. |
| **Firecrawl** | [AnyDoc #225](https://github.com/firecrawl/anydoc/pull/225) — at head `f313135`, 301 local tests pass and the three new table-rendering tests fail without the fix. The [current hosted run](https://github.com/firecrawl/anydoc/actions/runs/46291250340) needs maintainer authorization. |
| **Supabase** | [Supabase #53197](https://github.com/supabase/supabase/pull/53197) — at head `cde5631`, exact `deno.jsonc` is detected and legacy JSON suffix matching remains. Studio preview checks need deployment authorization, and [Studio tests and build](https://github.com/supabase/supabase/actions/runs/46368768816) need maintainer authorization. |

**Update:** [Intel dokimi #705](https://github.com/intel/dokimi/pull/705) is now a verified public upstream merge (November 21, 2026, 5:10 AM IST). It is listed as External Org above and is not on the company allowlist.

</details>


### Developer tools — install and use

| Project | What it does | Install / try | Validation |
| --- | --- | --- | --- |
| [**Codex Insights**](https://github.com/mangeshraut712/codex-insights) | Private HTML/JSON workflow reports from Codex sessions; optional shareable aggregate profile. Local-only mode makes zero model calls. | `npx @mangeshraut712/codex-insights@0.7.2 --local-only` | [115 tests and 20 synthetic CLI/browser journeys](https://github.com/mangeshraut712/codex-insights/pull/23) |
| [**Mangesh’s Merge Guide**](https://github.com/mangeshraut712/mangeshs-merge-guide) | Contribution workflow from issue selection and reproduction through testing, PR review and follow-through. | `npx @mangeshraut712/merge-guide@0.1.4 install --target codex` | [Installer, helper and upgrade-safety checks](https://github.com/mangeshraut712/mangeshs-merge-guide/pull/1) |

Both packages publish npm provenance. On **November 23, 2026**, I ran Insights from a fresh npm cache and installed Merge Guide into a clean Codex project. Use the [Insights plugin installation guide](https://github.com/mangeshraut712/codex-insights#install-insights) to invoke `$insights` inside Codex. Invoke Merge Guide as `$oss-contribution-insights`. [Insights on npm](https://www.npmjs.com/package/@mangeshraut712/codex-insights/v/0.7.2) · [Merge Guide on npm](https://www.npmjs.com/package/@mangeshraut712/merge-guide/v/0.1.4).

---

### More projects

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261102-readability" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-light.svg?v=20261102-readability" />
    <img alt="More projects: Hindai, Stanford CS336, Codex Insights, Vitals.AI, erdos142, sarvam-ai-cookbook" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261102-readability" />
  </picture>
</p>

- [**Actions Nurse**](https://github.com/mangeshraut712/actions-nurse) — Open Agent Hackathon 2026 Wildcard track (author-recorded submission: 28 Oct 2026 4:30 AM IST, [hub](https://hackathon.genai.works/submissions?hackathon_id=019fd164-82b9-7382-a536-d9093c576ed2)). CI triage agent: Rules + optional Gemma, Meterless H-MEM, labelled Zetaris fixtures with optional live read-only evidence. [submission stamp](https://github.com/mangeshraut712/actions-nurse/blob/main/docs/OPEN-AGENT-SUBMISSION.md).

- [**Asset Intelligence Copilot**](https://github.com/mangeshraut712/asset-intelligence-copilot) — FlytBase challenge entry (AI Hackers Collective × Hacktoberfest 2026 Hack Day). Chat copilot for oil-field operators: deterministic tools compute numbers, answers cite record IDs and SOP passages, Gemma 4 for planning/phrasing. Local; MIT.

---

<details>
<summary><b>Architecture</b> — patterns across these projects</summary>

Conceptual patterns across separate projects; arrows do not assert one integrated deployment.

```mermaid
flowchart LR
  subgraph Client
    B[Browser<br/>Next.js · React]
  end
  subgraph Runtime
    WS[WebSocket agent server<br/>seq reorder · dedupe · RESUME replay]
    API[FastAPI / Express gateway<br/>rate limits · circuit breaker]
  end
  subgraph Models_Tools_Data["Models · Tools · Data"]
    OR[OpenRouter / Workers AI<br/>project-specific routing]
    MCP[MCP-style tool registry<br/>tool calling]
    VAD[WebRTC VAD · speech]
    RAG[BM25 / TF-IDF retrieval<br/>eval gates]
    DB[(Supabase Postgres<br/>RLS policies)]
  end
  subgraph Ops
    CI[GitHub Actions CI<br/>F1 gate · offline eval]
    DEP[Docker · Cloudflare · GitHub Pages]
  end
  B <--> WS
  B --> API
  WS --> MCP
  API --> OR
  API --> RAG
  API --> DB
  B --> VAD
  MCP --> OR
  CI --> DEP
```

| Pattern | Where it lives | Evidence |
| --- | --- | --- |
| Ordered, deduplicated streaming + `RESUME` | agent-console | [reorderBuffer.ts](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/reorderBuffer.ts) · [tests](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/__tests__/reorderBuffer.test.ts) · [DECISIONS.md](https://github.com/mangeshraut712/agent-console/blob/main/DECISIONS.md) |
| Rate limits + circuit breaker | Gravity-SaaS-Agent gateway | [rate-limiter.ts](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/apps/gateway/src/services/rate-limiter.ts) · [circuit-breaker.ts](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/apps/gateway/src/services/circuit-breaker.ts) · [unit tests](https://github.com/mangeshraut712/Gravity-SaaS-Agent/tree/main/tests/unit/gateway) |
| Tenant isolation (RLS) | Gravity-SaaS-Agent | [supabase/schema.sql](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/supabase/schema.sql) |
| MCP-style tools (**simulated**) | Gravity-SaaS-Agent | [mcp-client](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/packages/mcp-client/src/index.ts) |
| Workers AI + optional OpenRouter | Hindai | [hindai-gemma worker](https://github.com/mangeshraut712/Hindai/blob/main/workers/hindai-gemma/src/index.ts) |
| CI gates, live APIs off | ai-ml-portfolio | [ci.yml](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/.github/workflows/ci.yml) (`EVAL_LIVE: "0"`, VAD `challenge_pass.py`) |
| Containers | agent-console · Gravity-SaaS-Agent | [docker-compose.yml](https://github.com/mangeshraut712/agent-console/blob/main/docker-compose.yml) · [docker-compose.yml](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/docker-compose.yml) |

</details>

<details>
<summary><b>AI engineering stack</b> — tools and dependency evidence</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-dark.svg?v=20261102-audit" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-light.svg?v=20261102-audit" />
    <img alt="AI stack" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-dark.svg?v=20261102-audit" />
  </picture>
</p>

The card lists tools I use or explore. **The manifests below verify declared dependencies (checked 2026-11-10), not installed versions or live deployment.**

| Repo | Declared stack | Manifest |
| --- | --- | --- |
| ai-ml-portfolio | NumPy · webrtcvad · librosa · rank-bm25 · scikit-learn | [pyproject.toml](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/pyproject.toml) |
| agent-console | Next.js 16.4.3 · React 19.1 · TypeScript 5.8 · Turbopack · ws | [package.json](https://github.com/mangeshraut712/agent-console/blob/main/package.json) |
| Hindai | Next.js 15.5 · React 19.2 · Cloudflare Workers AI | [package.json](https://github.com/mangeshraut712/Hindai/blob/main/package.json) · [workers/hindai-gemma](https://github.com/mangeshraut712/Hindai/tree/main/workers/hindai-gemma) |
| Gravity-SaaS-Agent | Next.js 16.4 dashboard · Express 4 gateway · Supabase | [apps](https://github.com/mangeshraut712/Gravity-SaaS-Agent/tree/main/apps) |
| mangeshrautarchive | FastAPI · Uvicorn · Pydantic 2 · httpx | [requirements.txt](https://github.com/mangeshraut712/mangeshrautarchive/blob/main/requirements.txt) |
| career-agent-pro | FastAPI · OpenAI SDK · Pydantic 2 | [backend/requirements.txt](https://github.com/mangeshraut712/career-agent-pro/blob/main/backend/requirements.txt) |
| sarvam-ai-cookbook | Sarvam SDK · Flask-SocketIO · websockets | [Realtime_Speech_Captioning/requirements.txt](https://github.com/mangeshraut712/sarvam-ai-cookbook/blob/main/examples/Realtime_Speech_Captioning/requirements.txt) |

</details>

<details>
<summary><b>Now</b> — what I'm building in Q4 2026</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/focus-dark.svg?v=20261102-audit" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/focus-light.svg?v=20261102-audit" />
    <img alt="Currently building" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/focus-dark.svg?v=20261102-audit" />
  </picture>
</p>

| Track | Where | Latest verified status / evidence |
| --- | --- | --- |
| Speech AI / VAD | [ai-ml-portfolio · labs/vad](https://github.com/mangeshraut712/ai-ml-portfolio/tree/main/labs/vad) | CI + VAD FULL_PASS gate green · [Nov 3 run](https://github.com/mangeshraut712/ai-ml-portfolio/actions/runs/41631353871) |
| RAG eval | [ai-ml-portfolio · labs/llm-eval](https://github.com/mangeshraut712/ai-ml-portfolio/tree/main/labs/llm-eval) | Offline stub report; live mode off in CI |
| Agent tooling | [agent-console](https://github.com/mangeshraut712/agent-console) · [actions-nurse](https://github.com/mangeshraut712/actions-nurse) | Incident Desk seeded replay shipped; live Nebius path not executed |
| MCP apps | [Gravity-SaaS-Agent](https://github.com/mangeshraut712/Gravity-SaaS-Agent) · upstream [awslabs/mcp](https://github.com/awslabs/mcp/pull/4846) | Registry simulated · 4 awslabs/mcp merges |
| Developer tools | [Codex Insights](https://github.com/mangeshraut712/codex-insights) · [Merge Guide](https://github.com/mangeshraut712/mangeshs-merge-guide) | Published npm packages with provenance and verified CLI commands |
| OSS frameworks | [scoreboard](data/oss-scoreboard.json) | 117 of 125 allowlist merges landed in Q4 |

```text
Q4 2026 allowlist merges   Oct  19  ███████████████████░░░░░░░░░
                           Nov  67  ███████████████████████████████████████████████████████████████████  (through Nov 30, IST)
                           Dec  20  ████████████████████  (through Dec 4, IST)
```

</details>

<details>
<summary><b>OSS merge pace</b> — allowlist merges by month</summary>

Merge dates from the [scoreboard](data/oss-scoreboard.json), grouped by IST month. November is partial (through 2026-11-29).

```mermaid
xychart-beta
  title "Allowlist merges per month (2026)"
  x-axis [Jul, Aug, Sep, Oct, Nov]
  y-axis "Merged PRs" 0 --> 65
  bar [2, 3, 3, 19, 61]
```

| Repo (top 5) | Merged |
| --- | ---: |
| [awslabs/visual-asset-management-system](https://github.com/awslabs/visual-asset-management-system/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 30 |
| [awslabs/stickler](https://github.com/awslabs/stickler/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 9 |
| [microsoft/physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 8 |
| [apple/password-manager-resources](https://github.com/apple/password-manager-resources/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 7 |
| [adobe/react-spectrum](https://github.com/adobe/react-spectrum/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 6 |

</details>

<details>
<summary><b>In review</b> — open upstream pull requests</summary>

GitHub search returned **135 open public PRs outside my account** on November 30, 2026 (IST). [View the public inventory](https://github.com/search?q=author%3Amangeshraut712+is%3Apr+is%3Aopen+is%3Apublic+-user%3Amangeshraut712&type=pullrequests). Open PRs are not counted as merged; check the live list for current review status.

Closest to merge, as of November 30, 2026 (IST):

- [Adobe React Spectrum #10841](https://github.com/adobe/react-spectrum/pull/10841) — one approval on the current commit, with reported CircleCI checks passing. GitHub still blocks merging, and the [title workflow](https://github.com/adobe/react-spectrum/actions/runs/43832376729) has not run. The exact branch rule is not public.
- [AWS Stickler #558](https://github.com/awslabs/stickler/pull/558) — [changes requested after 1.1.0](https://github.com/awslabs/stickler/pull/558#pullrequestreview-6197345134): align the README and regression expectation with the default for arrays of models.
- [Walmart Concord #1427](https://github.com/walmartlabs/concord/pull/1427) — all six reported checks passed on the current commit; still awaiting an approving review.

</details>

<details>
<summary><b>Principles, writing, trajectory</b></summary>

**Engineering principles** — each one, where it shows up in code

- **Measure everything; ship the gate with the number** — VAD F1 gate runs in [CI](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/.github/workflows/ci.yml) and fails below threshold
- **Local-first; CI must not depend on a live API** — CI sets `EVAL_LIVE: "0"`; agent-console ships a key-free [replay](https://github.com/mangeshraut712/agent-console/blob/main/src/agent/replay.ts)
- **Reliability over novelty** — tested [circuit breaker](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/tests/unit/gateway/circuit-breaker.test.ts) and [rate limiter](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/tests/unit/gateway/rate-limiter.test.ts)
- **AI should augment, not obscure, the system** — Incident Desk shows the planner/tool trace and scorecard ([eval.ts](https://github.com/mangeshraut712/agent-console/blob/main/src/agent/eval.ts))
- **Developer experience matters; simple systems scale better** — `make verify-all` runs the tests, VAD gate and offline eval with no API keys

Details: [INTERVIEW_NOTES.md](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/INTERVIEW_NOTES.md)

**Writing** — [Technical writings RSS](https://mangeshraut712.github.io/mangeshrautarchive/rss.xml) (20 posts in the feed)

| Date | Latest posts |
| --- | --- |
| Oct 29, 2026 | [Touchscreen MacBook Pro field notes](https://mangeshraut712.github.io/mangeshrautarchive/blog/macbook-pro-touchscreen-proled-xdr-2026.html) |
| Oct 28, 2026 | [Gemini 4 Argon and Carbon field notes](https://mangeshraut712.github.io/mangeshrautarchive/blog/gemini-4-argon-and-carbon-deepmind-2026.html) |
| Sep 29, 2026 | [OpenAI DevDay 2026: models, ongoing agents, reliable workflows](https://mangeshraut712.github.io/mangeshrautarchive/blog/openai-devday-2026.html) |
| Sep 10, 2026 | [Razorpay Vulcan: evaluating a payments foundation model](https://mangeshraut712.github.io/mangeshrautarchive/blog/razorpay-vulcan-payments-foundation-model.html) |

**Trajectory**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-dark.svg?v=2026120623" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-light.svg?v=2026120623" />
    <img alt="Contribution trajectory by year" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-dark.svg?v=2026120623" />
  </picture>
</p>

Figures from the [repository's GitHub snapshot](data/github-snapshot.json), collected **2026-12-06 23:23 UTC**:

| 2026 activity | Count |
| --- | ---: |
| Contribution-calendar total (YTD) | 8,103 |
| Rolling 1-year calendar contributions | 8,528 |
| Commits | 4,700 |
| Pull requests | 2,378 |
| Reviews | 424 |
| Issues | 278 |
| All-time contributions | 9,750 |

The calendar total and activity-type counts are separate GitHub measures; the rows are not presented as a sum.

The [public contribution graph](https://github.com/users/mangeshraut712/contributions) has since passed **8,000 rolling-year contributions**. The table above preserves the earlier timestamped snapshot for comparison.

**Public repository inventory · November 29, 2026:** **137 repositories** on this account: [46 original repositories](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Afalse&type=repositories) and [91 forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Aonly&type=repositories).

<p align="center">
  <a href="https://github.com/mangeshraut712?tab=overview&from=2021-01-01&to=2026-12-31">Contribution graph</a>
  ·
  <a href="https://github.com/mangeshraut712/mangeshraut712/blob/main/data/github-snapshot.json">yearly snapshot JSON</a>
</p>

</details>
