<!-- Profile README · Apple-clean · charcoal on #f5f5f7 / near-black · Nov 2026 -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-dark.svg?v=2026121103" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-light.svg?v=2026121103" />
    <img alt="Mangesh Raut — Software Engineer" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/banner-dark.svg?v=2026121103" />
  </picture>
</p>

I’m Mangesh Raut, a software engineer. I turn bugs people can describe into tests maintainers can run, and I build tools that help the next contributor do the same.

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

### Practical tools

| Project | What you can try |
| --- | --- |
| [Codex Insights](https://github.com/mangeshraut712/codex-insights#install-insights) | Generate a private HTML/JSON report from local Codex sessions, without model calls in local-only mode. [Test evidence](https://github.com/mangeshraut712/codex-insights/pull/23). |
| [Actions Nurse](https://github.com/mangeshraut712/actions-nurse#readme) | Run a no-key replay of a historical CI annotation and a synthetic TypeScript failure. [Replay instructions](https://github.com/mangeshraut712/actions-nurse/blob/2912742614013e4b4b924fbabf899ac2c22afee9/docs/historic-ci-case-study.md#offline-cli-replay) · [Open Agent Hackathon submission notes](https://github.com/mangeshraut712/actions-nurse/blob/main/docs/OPEN-AGENT-SUBMISSION.md). |
| [Document Scanner](https://github.com/mangeshraut712/document-scanner-cv#readme) | Straighten a photographed document in a browser or run the Python scanner locally. |
| [Forge API Platform](https://github.com/mangeshraut712/forge-api-platform#readme) | Run a self-hosted API with scoped keys, quotas, and idempotent writes. |
| [Gravekeeper](https://github.com/mangeshraut712/gravekeeper#readme) | Trace what survives of an abandoned repository or website using archived snapshots. |

<details>
<summary><b>Selected engineering impact</b></summary>

<br>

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

</details>

### Engineering portfolio

| Project | What it proves | Guardrails | Proof |
| --- | --- | --- | --- |
| [**ai-ml-portfolio**](https://github.com/mangeshraut712/ai-ml-portfolio) — speech VAD + RAG eval + NumPy ML from scratch | Measured VAD F1 gates (real audio + synthetic labels). Offline RAG/LLM eval with retrieval metrics; CI uses **stub** providers | Acceptance gate fails CI below fixed thresholds; eval falls back to stubs when keys are missing | [MODEL_CARD](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/vad/MODEL_CARD.md) · [RESULTS](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/RESULTS.md) |
| [**agent-console · Incident Desk**](https://github.com/mangeshraut712/agent-console) — seeded on-call investigation + protocol console | Labelled, key-free replay of Northwind incidents; planner/tool trace, verdict and seed-based scorecard | Live-capable Nemotron planner via Nebius (**not executed**); telemetry stays seeded. Original WebSocket reorder/dedupe and `RESUME` console retained | [Agent implementation](https://github.com/mangeshraut712/agent-console/tree/main/src/agent) · [Protocol decisions](https://github.com/mangeshraut712/agent-console/blob/main/DECISIONS.md) · [Pages replay demo](https://mangeshraut712.github.io/agent-console/) |
| [**Gravity-SaaS-Agent**](https://github.com/mangeshraut712/Gravity-SaaS-Agent) — multi-tenant agent SaaS starter | MCP-style simulated tool registry, skills scaffold, billing events, operator dashboard | Tier rate limits, Supabase RLS policies, OpenRouter retries/circuit breaker and labelled echo fallback. Channel adapters are **simulators**, not live Business API | [README](https://github.com/mangeshraut712/Gravity-SaaS-Agent#readme) · [CI](https://github.com/mangeshraut712/Gravity-SaaS-Agent/actions/workflows/ci.yml) |

---

### Offline retrieval evaluation

In the [recorded TF-IDF stub run](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/RESULTS.md), Recall@5 was **1.000**, MRR **0.981**, and nDCG@5 **0.986** on 40 gold questions over 10 FAQ documents. The 15 adversarial items are a separate abstention check, not part of the retrieval scores. No live provider was called. [Dataset](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/labs/llm-eval/DATA_CARD.md) · [Source audit and measurement limits](docs/PROFILE-AUDIT.md).

---

<details>
<summary><b>Open-source contributions</b></summary>

<br>

```text
204 / 250  ████████████████░░░░  81.6%
```

[Evidence and scope](data/oss-scoreboard.json)

Target: 250 verified public upstream merges. Current contribution work is focused on Anthropic, Tesla, SpaceX/xAI, Cisco, Perplexity, Firecrawl, and Supabase. JPMorgan Chase remains on the first-merge watchlist for status checks only.

#### By company group and open-source organization (allowlist & ecosystem scoreboard)

| Organization / Company | GitHub Owner | Merged | Scope | Repositories & Focus |
| :--- | :--- | ---: | :---: | :--- |
| [Amazon/AWS](https://github.com/awslabs/social-messaging-agent-runtime-toolkit/pull/207) | `awslabs` | 56 | Target Company | MCP, Stickler, Social Messaging Agent Runtime Toolkit & Visual Asset Management System |
| [Microsoft](https://github.com/microsoft/playwright/pull/44030) | `microsoft` | 15 | Target Company | Playwright docs, [Semantic Kernel](https://github.com/microsoft/semantic-kernel/pull/14668), [physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain/pull/2071), [WinApp CLI](https://github.com/microsoft/winappCli/pull/1258), hve-core, winget-pkgs & [jbpf](https://github.com/microsoft/jbpf/pull/136), and [SandDance embed snapshot reset](https://github.com/microsoft/SandDance/pull/870) |
| [Apple](https://github.com/apple/pkl-intellij/pull/294) | `apple` | 8 | Target Company | Pkl IntelliJ CLI runner, password-manager resources & JSON schemas |
| [Adobe](https://github.com/adobe/react-spectrum/pull/10860) | `adobe` | 6 | Target Company | React Aria / Spectrum: form validation, CheckboxGroup, ComboBox selection & locale dates |
| [NVIDIA](https://github.com/NVIDIA/cuda-python/pull/3241) | `NVIDIA` | 5 | Target Company | CUDA Python test harness & TensorRT tooling/CI integration |
| [Google](https://github.com/google/sbsim/pull/187) | `google` · `google-gemini` | 4 | Target Company | [ADK Go](https://github.com/google/adk-go/pull/1956), sbsim BUILD cleanup & [Gemini cookbook](https://github.com/google-gemini/cookbook/pull/1449) |
| [Sarvam AI](https://github.com/sarvamai/sarvam-ai-cookbook/pull/185) | `sarvamai` | 2 | Target Company | Sarvam AI Cookbook CI workflows & example execution |
| [Salesforce](https://github.com/salesforce/zana/pull/725) | `salesforce` | 5 | Target Company | [AgentScript](https://github.com/salesforce/agentscript/pull/106) post-action transition compiler handoff, Zana Windows npm Claude provider, [Evalon sender identity](https://github.com/salesforce/evalon/pull/28) & [Zana UTF-8 locale parity](https://github.com/salesforce/zana/pull/1016); [Zana PDF download fallback](https://github.com/salesforce/zana/pull/1029) |
| [AMD](https://github.com/amd/gaia/pull/6656) | `amd` | 12 | Target Company | GAIA memory bootstrap confidence parsing and [cached chat attachment removal](https://github.com/amd/gaia/pull/9560) and [feature downgrade notices](https://github.com/amd/gaia/pull/9668) |
| [Comcast](https://github.com/Comcast/xCOMPASS/pull/34) | `Comcast` | 2 | Target Company | xCOMPASS contributor-guide links · [Fishymetrics credential profiles from file](https://github.com/Comcast/fishymetrics/pull/192) |
| [IBM](https://github.com/IBM/javacore-analyser/pull/622) | `IBM` · `carbon-design-system` | 3 | Target Company | Alchemy Logging (Go goroutine-ID formatting), Javacore Analyser (thread link routing) & [Carbon DatePicker keyboard close](https://github.com/carbon-design-system/carbon/pull/24019) |
| [Meta](https://github.com/meta/lexical/pull/9707) | `meta` | 1 | Target Company | Lexical rich-text editor framework |
| [Moonshot AI](https://github.com/MoonshotAI/kimi-code/pull/2416) | `MoonshotAI` | 1 | Target Company | kimi-code models.dev fallback provider configuration |
| [Netflix](https://github.com/Netflix/vmaf/pull/1712) | `Netflix` | 2 | Target Company | VMAF (CLI long-opt integer parsing) & DGS codegen (Kotlin client generation) |
| [OpenAI](https://github.com/openai/codex-security/pull/754) | `openai` | 1 | Target Company | codex-security CLI error guidance & output clarity |
| [Samsung](https://github.com/Samsung/CredSweeper/pull/997) | `Samsung` | 1 | Target Company | CredSweeper credential scanner install-guide documentation |
| [Walmart](https://github.com/walmartlabs/json-to-simple-graphql-schema/pull/50) | `walmartlabs` | 3 | Target Company | JSON-to-GraphQL CLI compatibility on Node.js 22+ & [Lacinia documentation cleanup](https://github.com/walmartlabs/lacinia/pull/478) · [Concord empty-loop outputs](https://github.com/walmartlabs/concord/pull/1428) |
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
| [Lightning AI](https://github.com/Lightning-AI/sdk/pull/262) | `Lightning-AI` | 2 | External Org | CLI startup portability and [offline imports and help](https://github.com/Lightning-AI/sdk/pull/270) |
| [LG](https://github.com/fosslight/fosslight_util/pull/328) | `fosslight` | 2 | Target Company | FOSSLight wildcard exclusions in [Scanner #328](https://github.com/fosslight/fosslight_util/pull/328) and [Prechecker #334](https://github.com/fosslight/fosslight_util/pull/334) |
| [Side Hustle Hourly](https://github.com/scrapertweeter3-prog/side-hustle-hourly/pull/4) | `scrapertweeter3-prog` | 2 | External OSS | Consistent comparison reports and exit codes; reject zero total hours |
| [PQC Migration Skill](https://github.com/sujalmallick/pqc-migration-skill/pull/24) | `sujalmallick` | 3 | External OSS | Recognize more key formats, [clarify IPv6 input errors](https://github.com/sujalmallick/pqc-migration-skill/pull/23), and [distinguish probe failures from unsupported TLS](https://github.com/sujalmallick/pqc-migration-skill/pull/43) |
| [Datallmhub](https://github.com/datallmhub/agentflow4j-cookbook/pull/16) | `datallmhub` | 7 | External Org | Cookbook build verification and [offline web research](https://github.com/datallmhub/agentflow4j-cookbook/pull/24), [Kotlin interoperability](https://github.com/datallmhub/agentflow4j/pull/135), [Maven compatibility](https://github.com/datallmhub/agentflow4j/pull/144) and [strict docs link checks](https://github.com/datallmhub/agentflow4j/pull/145) |
| [BrigadeStack](https://github.com/escoffier-labs/brigadestack/pull/3386) | `escoffier-labs` | 3 | External Org | CLI validation and JSON diagnostics |
| [Snaglet](https://github.com/snaglet-org/snaglet/pull/150) | `snaglet-org` | 1 | External Org | Consistent literal matching in table searches |
| [Ethan-da-Tech-Wizard](https://github.com/Ethan-da-Tech-Wizard/ethan-cli-kit/pull/5) | `Ethan-da-Tech-Wizard` | 2 | External OSS | Offline telemetry tests and report output |
| [Money Redux](https://github.com/seud0nym/money-redux/pull/71) | `seud0nym` | 1 | External OSS | Repository-root commands for schema tests |
| [Prompttest and MCP Server Docs Search](https://github.com/metraflaxtech-png/prompttest/pull/20) | `metraflaxtech-png` | 9 | External OSS | [Structured-output validation](https://github.com/metraflaxtech-png/prompttest/pull/28), search ranking and [index statistics](https://github.com/metraflaxtech-png/mcp-server-docs-search/pull/43) |
| [MemWhale](https://github.com/wuisabel-gif/MemWhale/pull/655) | `wuisabel-gif` | 2 | External OSS | Version consistency and integration-guide checks |
| [Harflow and Jsondrift](https://github.com/ProstoAndriuha/harflow/pull/12) | `ProstoAndriuha` | 2 | External OSS | Header-redaction coverage and [cross-language stdin tests](https://github.com/ProstoAndriuha/jsondrift/pull/12) |
| [Postmortem AI](https://github.com/LMerikov/postmortem-ai/pull/72) | `LMerikov` | 3 | External OSS | Pytest discovery cleanup, frontend release-version consistency, and browser export tests across time zones |
| [Knockfirst](https://github.com/Dio77799/knockfirst/pull/10) | `Dio77799` | 1 | External OSS | Discover translated policy files without crowding out primary policies |
| [repowise](https://github.com/repowise-dev/repowise/pull/7061) | `repowise-dev` | 1 | External OSS | Bind Django function routes through their own URLconf imports |
| [Loophalt](https://github.com/loophalt/loophalt/pull/733) | `loophalt` | 1 | External Org | Static-analysis detection accuracy |
| [Agentest](https://github.com/srpadmanabhuni/agentest/pull/650) | `srpadmanabhuni` | 1 | External OSS | Regression fixture |
| **Total** | **49 Owners / Orgs** | **204** | **129 Goal · 75 Ext** | **74 Repositories across 204 verified merged pull requests** |

<details>
<summary><b>A. First-merge watchlist: 8 company groups</b></summary>

<br>

As of December 11, 2026 (IST), none of the 204 verified merges was under the GitHub owners represented below. A first merge counts when an upstream repository merges a public PR authored by `mangeshraut712`. The links below track review and CI separately.

| Target company group | Representative PR and next gate |
| :--- | :--- |
| **Anthropic** | [Agent SDK #1536](https://github.com/anthropics/claude-agent-sdk-python/pull/1536) — 20 client tests passed independently at current head `a013a1f`; the [hosted Test workflow](https://github.com/anthropics/claude-agent-sdk-python/actions/runs/46360304708), Lint and Security need maintainer authorization. [Python SDK #2039](https://github.com/anthropics/anthropic-sdk-python/pull/2039) is conflict-free at `f31463b`. Its [fork CI](https://github.com/anthropics/anthropic-sdk-python/actions/runs/48784051809) requires authorization. [Claude Code Action #1938](https://github.com/anthropics/claude-code-action/pull/1938) is open and its [current-head CI](https://github.com/anthropics/claude-code-action/actions/runs/46386960838) needs maintainer authorization. The overlapping [#1809](https://github.com/anthropics/claude-code-action/pull/1809) remains open. |
| **Tesla** | [Fixed Containers #249](https://github.com/teslamotors/fixed-containers/pull/249) — all 251 affected tests at `9f1098e` passed on [Ubuntu 22.04 with GCC 11.4](https://github.com/mangeshraut712/fixed-containers/actions/runs/48792522929/job/150009067661). Upstream GitHub Actions reports failed [Linux](https://github.com/teslamotors/fixed-containers/actions/runs/41308585441), [Clang](https://github.com/teslamotors/fixed-containers/actions/runs/41308585503), [Windows](https://github.com/teslamotors/fixed-containers/actions/runs/41308585400) and [CodeQL](https://github.com/teslamotors/fixed-containers/actions/runs/41308585410) runs. All four expired while awaiting workflow authorization. The [run for Kafka Helmsman #101](https://github.com/teslamotors/kafka-helmsman/actions/runs/41837350267) expired for the same reason. |
| **SpaceX / xAI** | [x-algorithm #265](https://github.com/xai-org/x-algorithm/pull/265) is conflict-free with two passing Socket checks and no Actions run on the current head. [X Chat SDK #78](https://github.com/xdevplatform/chat-xdk/pull/78) is conflict-free at `32872b9`. The Alpine native library built and loaded locally. The [fork CI run](https://github.com/xdevplatform/chat-xdk/actions/runs/48784438140) requires maintainer authorization. [Cursor Priompt #31](https://github.com/anysphere/priompt/pull/31) has no reported head checks. Count these repositories under [one company group](https://x.ai/news/xai-joins-spacex), [including Cursor](https://cursor.com/en-US/blog/joining-spacex). |
| **JPMorgan Chase** | [Jupyter FS #409](https://github.com/jpmorganchase/jupyter-fs/pull/409) — feedback on per-entry network calls was addressed. The [current-head workflow](https://github.com/jpmorganchase/jupyter-fs/actions/runs/45343524537) has not run; maintainer authorization and independent review are next. |
| **Cisco** | [ACI #1525](https://github.com/CiscoDevNet/terraform-provider-aci/pull/1525) passed six checks. A [maintainer reproduced the fix](https://github.com/CiscoDevNet/terraform-provider-aci/pull/1525#issuecomment-7545911828). Formal review is pending. Both review threads on [Meraki #337](https://github.com/CiscoDevNet/terraform-provider-meraki/pull/337) are resolved. [Ansible ND #681](https://github.com/CiscoDevNet/ansible-nd/pull/681) — [CI](https://github.com/CiscoDevNet/ansible-nd/actions/runs/46475200161) and [collection certification](https://github.com/CiscoDevNet/ansible-nd/actions/runs/46475200697) need maintainer authorization. |
| **Perplexity** | [Numbat #100](https://github.com/perplexityai/numbat/pull/100) — the Windows command fix is open. Its [hosted workflow](https://github.com/perplexityai/numbat/actions/runs/42978937086) expired while awaiting approval, before any job ran. |
| **Firecrawl** | [AnyDoc #225](https://github.com/firecrawl/anydoc/pull/225) — at head `f313135`, 301 local tests pass and the three new table-rendering tests fail without the fix. The [current hosted run](https://github.com/firecrawl/anydoc/actions/runs/46291250340) needs maintainer authorization. |
| **Supabase** | [Supabase #53197](https://github.com/supabase/supabase/pull/53197) — the branch conflict is resolved at `4a67e8d`. All 65 local tests passed, including six cases that failed against upstream. [Studio tests and build](https://github.com/supabase/supabase/actions/runs/48783750598) await maintainer authorization. |

**Update:** [Intel dokimi #705](https://github.com/intel/dokimi/pull/705) is now a verified public upstream merge (November 21, 2026, 5:10 AM IST). It is listed as External Org above and is not on the company allowlist.

</details>

</details>

### More projects

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261102-readability" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-light.svg?v=20261102-readability" />
    <img alt="More projects: Hindai, Stanford CS336, Codex Insights, Vitals.AI, erdos142, sarvam-ai-cookbook" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261102-readability" />
  </picture>
</p>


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
<summary><b>Now</b> — current engineering focus</summary>

- Test model behavior against small, reproducible benchmarks, including noisy speech.
- Make CI failures and agent decisions easier to explain with local replays and trace evidence.
- Finish focused upstream fixes with maintainers. The [OSS scoreboard](data/oss-scoreboard.json) carries the current merge counts.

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
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-dark.svg?v=2026121103" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-light.svg?v=2026121103" />
    <img alt="Contribution trajectory by year" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/trajectory-dark.svg?v=2026121103" />
  </picture>
</p>

Figures from the [repository's GitHub snapshot](data/github-snapshot.json), collected **2026-12-11 03:29 UTC**:

| 2026 activity | Count |
| --- | ---: |
| Contribution-calendar total (YTD) | 8,868 |
| Rolling 1-year calendar contributions | 9,243 |
| Commits | 4,892 |
| Pull requests | 2,656 |
| Reviews | 442 |
| Issues | 280 |
| All-time contributions | 10,515 |

The calendar total and activity-type counts are separate GitHub measures; the rows are not presented as a sum.

The [public contribution graph](https://github.com/users/mangeshraut712/contributions) has since passed **8,000 rolling-year contributions**. The table above preserves the earlier timestamped snapshot for comparison.

**Public repository inventory · November 29, 2026:** **137 repositories** on this account: [46 original repositories](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Afalse&type=repositories) and [91 forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Aonly&type=repositories).

<p align="center">
  <a href="https://github.com/mangeshraut712?tab=overview&from=2021-01-01&to=2026-12-31">Contribution graph</a>
  ·
  <a href="https://github.com/mangeshraut712/mangeshraut712/blob/main/data/github-snapshot.json">yearly snapshot JSON</a>
</p>

</details>
