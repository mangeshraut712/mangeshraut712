<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/banner-light.svg" />
    <img alt="Mangesh Raut · Software engineer working on applied AI and developer tools · Open to work" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/banner-dark.svg" />
  </picture>
</p>

I’m **Mangesh Raut**, a software engineer building **developer tools, real-time apps and AI evaluations**. When something breaks, I look for the smallest test that explains why.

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

<p align="center">
  <a href="#featured-projects">Projects</a> ·
  <a href="#open-source-contributions">Open source</a> ·
  <a href="#target-organizations">Targets</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#github-activity">Activity</a> ·
  <a href="#writing">Writing</a>
</p>

## Featured projects

**[Incident Desk](https://github.com/mangeshraut712/agent-console) · AI agents and real-time systems**

Why did checkout slow down? [Replay the investigation](https://mangeshraut712.github.io/agent-console/) and follow the agent from its first log query to its verdict. The demo uses recorded incidents and runs without a key. I built a scorecard to check the trace and a [WebSocket console](https://github.com/mangeshraut712/agent-console/blob/main/DECISIONS.md) that puts events back in order after a reconnect.

**[Mangesh’s Merge Guide](https://github.com/mangeshraut712/mangeshs-merge-guide) · Developer tools**

I turned my open-source workflow into a skill that helps contributors reproduce a bug, test a fix and respond to review. It also flags blocked PRs and outdated threads. [Try the walkthrough](https://github.com/mangeshraut712/mangeshs-merge-guide/blob/main/docs/walkthrough.md) · [Install from npm](https://github.com/mangeshraut712/mangeshs-merge-guide/blob/v0.1.9/docs/installer.md)

**[Cubey Core](https://github.com/mangeshraut712/ai-rubiks-cube) · Algorithms and visualization**

[Open the 2×2 cube lab](https://mangeshraut712.github.io/ai-rubiks-cube/legacy-2x2-solver/index.html) and compare how BFS, A* and IDA* solve a scramble. The lab shares one cube engine across the solvers so you can step through each solution move by move.

## Open-source contributions

<!-- merges:start -->
**208 / 250 (83.2%)** upstream PRs merged across **76 repositories** as of December 13, 2026 (IST). Repositories owned by **39 GitHub organizations** account for 176 merges. The other 32 are in individually owned repositories.

| Recent merge | What changed |
| --- | --- |
| [WhoBurnedMore #40](https://github.com/arhxam/whoburnedmore/pull/40) | Clarified what routine sync shares and what additional evidence verification collects. |
| [Agentest #652](https://github.com/srpadmanabhuni/agentest/pull/652) | Added paired test traces for instructions embedded in quoted text. |
| [Agentest #653](https://github.com/srpadmanabhuni/agentest/pull/653) | Added paired test traces for undoing completed steps in reverse order. |
| [Supabase · pg-toolbelt #743](https://github.com/supabase/pg-toolbelt/pull/743) | Excluded unit tests from the pg-delta npm package and checked the file list produced by `npm pack`. |
| [Agentest #650](https://github.com/srpadmanabhuni/agentest/pull/650) | Added paired traces that check whether an agent actually wrote a record after reading a hidden HTML comment. |
<!-- merges:end -->

<details>
<summary><b>Selected engineering impact</b></summary>

#### Google · ADK-Go · Replay code and output across model providers

I preserved code and output as labeled text when converting Gemini history to OpenAI requests. Tests check the order of text, images and code in both request formats, including empty code blocks. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/adk-go-history.html) · [Merged PR #1956](https://github.com/google/adk-go/pull/1956) · [Chat Completions tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/completions/request_test.go) · [Responses tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/responses/request_test.go).

#### Microsoft · Semantic Kernel · Validate the path the HTTP client will request

The URL allowlist and the HTTP client could interpret the same path differently. I aligned validation with path normalization. Runner tests check that rejected destinations trigger neither authentication nor an outbound request, and validator tests cover allowed paths. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/semantic-kernel-url-policy.html) · [Merged PR #14668](https://github.com/microsoft/semantic-kernel/pull/14668) · [Validator tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_server_url_validator.py) · [Runner tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_openapi_runner.py).

#### AWS Labs · PostgreSQL MCP · Keep database connections on the serving event loop

Startup succeeded but the first query could fail because the pool belonged to a closed event loop. I moved validation and cleanup into the server lifespan. Tests with database doubles check the first query after startup and shutdown when a connection stalls. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/postgres-mcp-event-loop.html) · [Merged PR #4846](https://github.com/awslabs/mcp/pull/4846) · [Regression tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_server_error_handling.py) · [Cleanup tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_db_connection_map.py).

#### IBM · Alchemy Logging · Keep concurrent Go logs aligned

Log columns shifted when a goroutine ID gained a digit. I padded the header to the widest ID seen so far and updated that width atomically. Tests check the emitted header as ID widths grow and shrink, and verify that resetting the logger clears the width. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/alchemy-go-log-headers.html) · [Merged PR #807](https://github.com/IBM/alchemy-logging/pull/807) · [Regression tests](https://github.com/IBM/alchemy-logging/blob/c22f4d658b2eaa96654a2508cdd0fd8b039d68ca/src/go/alog/alog_test.go).

#### Salesforce · AgentScript · Preserve the handoff after an action

I fixed a compiler case that dropped a topic transition after a tool action. The test checks both the next topic and the emitted handoff. [Portfolio case study](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/agentscript-topic-handoff.html) · [Merged PR #106](https://github.com/salesforce/agentscript/pull/106) · [Conditionals tests](https://github.com/salesforce/agentscript/blob/22fc597122db8c0bfc5f5e5e6d1f91645080c26f/packages/compiler/test/conditionals.test.ts).

</details>

### Target organizations

<!-- targets:start -->
**130 merged PRs across 19 of 30 target groups**. The other 78 merges are in the wider open-source community.

[204 open upstream PRs](https://github.com/search?q=author%3Amangeshraut712+is%3Apr+is%3Aopen+is%3Apublic+-user%3Amangeshraut712&type=pullrequests) · [Merge evidence and scope](data/oss-scoreboard.json)

| Merged PRs per group | Target organizations · latest merge |
| ---: | :--- |
| 56 | [Amazon/AWS](https://github.com/awslabs/visual-asset-management-system/pull/2441) |
| 15 | [Microsoft](https://github.com/microsoft/SandDance/pull/870) |
| 12 | [AMD](https://github.com/amd/gaia/pull/9882) |
| 8 | [Apple](https://github.com/apple/pkl-intellij/pull/294) |
| 6 | [Adobe](https://github.com/adobe/react-spectrum/pull/10842) |
| 5 | [NVIDIA](https://github.com/NVIDIA/cuda-python/pull/3240) · [Salesforce](https://github.com/salesforce/zana/pull/1029) |
| 4 | [Google](https://github.com/google/adk-go/pull/1956) |
| 3 | [IBM](https://github.com/carbon-design-system/carbon/pull/24019) · [Walmart](https://github.com/walmartlabs/concord/pull/1428) |
| 2 | [Comcast](https://github.com/Comcast/fishymetrics/pull/192) · [LG](https://github.com/fosslight/fosslight_util/pull/334) · [Netflix](https://github.com/Netflix/vmaf/pull/1712) · [Sarvam AI](https://github.com/sarvamai/sarvam-ai-cookbook/pull/185) |
| 1 | [Meta](https://github.com/meta/lexical/pull/9707) · [Moonshot AI](https://github.com/MoonshotAI/kimi-code/pull/2416) · [OpenAI](https://github.com/openai/codex-security/pull/754) · [Samsung](https://github.com/Samsung/CredSweeper/pull/997) · [Supabase](https://github.com/supabase/pg-toolbelt/pull/743) |
<!-- targets:end -->

<!-- watchlist:start -->
#### First-merge watchlist

**11 target groups with 0 merged PRs** · **84 open PRs** across 7 of them. Each count links to a live GitHub search.

| Target group | Merged PRs | Open PRs | Selected open PRs |
| :--- | ---: | ---: | :--- |
| **Cisco** | 0 | [20](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3ACiscoDevNet+org%3ACiscoTestAutomation+org%3Acisco+org%3Acisco-open&type=pullrequests) | [terraform-provider-aci #1525](https://github.com/CiscoDevNet/terraform-provider-aci/pull/1525) · [genieparser #1010](https://github.com/CiscoTestAutomation/genieparser/pull/1010) · [mlspp #477](https://github.com/cisco/mlspp/pull/477) · [otelify.sh #17](https://github.com/cisco-open/otelify.sh/pull/17) |
| **SpaceX / xAI** | 0 | [19](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Axai-org+org%3Axdevplatform+org%3Aanysphere+org%3Acursor&type=pullrequests) | [x-algorithm #265](https://github.com/xai-org/x-algorithm/pull/265) · [chat-xdk #78](https://github.com/xdevplatform/chat-xdk/pull/78) · [priompt #31](https://github.com/anysphere/priompt/pull/31) · [plugins #1195](https://github.com/cursor/plugins/pull/1195) |
| **Anthropic** | 0 | [15](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Aanthropics&type=pullrequests) | [claude-agent-sdk-python #1536](https://github.com/anthropics/claude-agent-sdk-python/pull/1536) |
| **JPMorgan Chase** | 0 | [11](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Ajpmorganchase&type=pullrequests) | [jupyter-fs #409](https://github.com/jpmorganchase/jupyter-fs/pull/409) |
| **Firecrawl** | 0 | [8](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Afirecrawl&type=pullrequests) | [anydoc #225](https://github.com/firecrawl/anydoc/pull/225) |
| **Tesla** | 0 | [6](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Ateslamotors&type=pullrequests) | [fixed-containers #249](https://github.com/teslamotors/fixed-containers/pull/249) |
| **Perplexity** | 0 | [5](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Aperplexityai&type=pullrequests) | [numbat #100](https://github.com/perplexityai/numbat/pull/100) |
| **Apache** | 0 | [0](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Aapache&type=pullrequests) | Tracking [apache](https://github.com/apache) |
| **DeepSeek** | 0 | [0](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Adeepseek-ai&type=pullrequests) | Tracking [deepseek-ai](https://github.com/deepseek-ai) |
| **MiniMax** | 0 | [0](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3AMiniMax-AI&type=pullrequests) | Tracking [MiniMax-AI](https://github.com/MiniMax-AI) |
| **UnitedHealth / Optum** | 0 | [0](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3AOptum&type=pullrequests) | Tracking [Optum](https://github.com/Optum) |
<!-- watchlist:end -->

<details>
<summary><b>Explore repositories and merged work</b></summary>

#### By company group and open-source organization

I group Google with Google Gemini, IBM with Carbon Design System, and SpaceX / xAI with X and Cursor. I count each public upstream PR once. The [merge search](https://github.com/search?q=author%3Amangeshraut712+is%3Apr+is%3Amerged+is%3Apublic+-user%3Amangeshraut712+-user%3Adayx61+-org%3Ahuggingface+-user%3ARoojool&type=pullrequests) excludes my own repositories, dayx61, Roojool and Hugging Face.

<!-- owners:start -->
| Organization / Company | GitHub Owner | Merged | Scope | Repositories & Focus |
| :--- | :--- | ---: | :---: | :--- |
| [Amazon/AWS](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aawslabs&type=pullrequests) | `awslabs` | 56 | Target Company | MCP, Stickler, Social Messaging Agent Runtime Toolkit & Visual Asset Management System |
| [Microsoft](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Amicrosoft&type=pullrequests) | `microsoft` | 15 | Target Company | Playwright docs, [Semantic Kernel](https://github.com/microsoft/semantic-kernel/pull/14668), [physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain/pull/2071), [WinApp CLI](https://github.com/microsoft/winappCli/pull/1258), hve-core, winget-pkgs & [jbpf](https://github.com/microsoft/jbpf/pull/136), and [SandDance embed snapshot reset](https://github.com/microsoft/SandDance/pull/870) |
| [AMD](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aamd&type=pullrequests) | `amd` | 12 | Target Company | GAIA memory bootstrap confidence parsing and [cached chat attachment removal](https://github.com/amd/gaia/pull/9560) and [feature downgrade notices](https://github.com/amd/gaia/pull/9668) |
| [Apple](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aapple&type=pullrequests) | `apple` | 8 | Target Company | Pkl IntelliJ CLI runner, password-manager resources & JSON schemas |
| [Adobe](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aadobe&type=pullrequests) | `adobe` | 6 | Target Company | React Aria / Spectrum: form validation, CheckboxGroup, ComboBox selection & locale dates |
| [NVIDIA](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ANVIDIA&type=pullrequests) | `NVIDIA` | 5 | Target Company | CUDA Python test harness & TensorRT tooling/CI integration |
| [Salesforce](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Asalesforce&type=pullrequests) | `salesforce` | 5 | Target Company | [AgentScript](https://github.com/salesforce/agentscript/pull/106) post-action transition compiler handoff, Zana Windows npm Claude provider, [Evalon sender identity](https://github.com/salesforce/evalon/pull/28) & [Zana UTF-8 locale parity](https://github.com/salesforce/zana/pull/1016); [Zana PDF download fallback](https://github.com/salesforce/zana/pull/1029) |
| [Google](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Agoogle+org%3Agoogle-gemini&type=pullrequests) | `google` · `google-gemini` | 4 | Target Company | [ADK Go](https://github.com/google/adk-go/pull/1956), sbsim BUILD cleanup & [Gemini cookbook](https://github.com/google-gemini/cookbook/pull/1449) |
| [IBM](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Acarbon-design-system+org%3AIBM&type=pullrequests) | `carbon-design-system` · `IBM` | 3 | Target Company | Alchemy Logging (Go goroutine-ID formatting), Javacore Analyser (thread link routing) & [Carbon DatePicker keyboard close](https://github.com/carbon-design-system/carbon/pull/24019) |
| [Walmart](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Awalmartlabs&type=pullrequests) | `walmartlabs` | 3 | Target Company | JSON-to-GraphQL CLI compatibility on Node.js 22+ & [Lacinia documentation cleanup](https://github.com/walmartlabs/lacinia/pull/478) · [Concord empty-loop outputs](https://github.com/walmartlabs/concord/pull/1428) |
| [Comcast](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3AComcast&type=pullrequests) | `Comcast` | 2 | Target Company | xCOMPASS contributor-guide links · [Fishymetrics credential profiles from file](https://github.com/Comcast/fishymetrics/pull/192) |
| [LG](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Afosslight&type=pullrequests) | `fosslight` | 2 | Target Company | FOSSLight wildcard exclusions in [Scanner #328](https://github.com/fosslight/fosslight_util/pull/328) and [Prechecker #334](https://github.com/fosslight/fosslight_util/pull/334) |
| [Netflix](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ANetflix&type=pullrequests) | `Netflix` | 2 | Target Company | VMAF (CLI long-opt integer parsing) & DGS codegen (Kotlin client generation) |
| [Sarvam AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Asarvamai&type=pullrequests) | `sarvamai` | 2 | Target Company | Sarvam AI Cookbook CI workflows & example execution |
| [Meta](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Ameta&type=pullrequests) | `meta` | 1 | Target Company | Lexical rich-text editor framework |
| [Moonshot AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3AMoonshotAI&type=pullrequests) | `MoonshotAI` | 1 | Target Company | kimi-code models.dev fallback provider configuration |
| [OpenAI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aopenai&type=pullrequests) | `openai` | 1 | Target Company | codex-security CLI error guidance & output clarity |
| [Samsung](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ASamsung&type=pullrequests) | `Samsung` | 1 | Target Company | CredSweeper credential scanner install-guide documentation |
| [Supabase](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Asupabase&type=pullrequests) | `supabase` | 1 | Target Company | Exclude unit tests from the pg-delta npm package |
| [Brekkylab](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Abrekkylab&type=pullrequests) | `brekkylab` | 17 | External Org | Backlot: media asset ingest, pipeline automation & test suites |
| [Prompttest and MCP Server Docs Search](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Ametraflaxtech-png&type=pullrequests) | `metraflaxtech-png` | 9 | External OSS | [Structured-output validation](https://github.com/metraflaxtech-png/prompttest/pull/28), search ranking and [index statistics](https://github.com/metraflaxtech-png/mcp-server-docs-search/pull/43) |
| [Datallmhub](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Adatallmhub&type=pullrequests) | `datallmhub` | 7 | External Org | Cookbook build verification and [offline web research](https://github.com/datallmhub/agentflow4j-cookbook/pull/24), [Kotlin interoperability](https://github.com/datallmhub/agentflow4j/pull/135), [Maven compatibility](https://github.com/datallmhub/agentflow4j/pull/144) and [strict docs link checks](https://github.com/datallmhub/agentflow4j/pull/145) |
| [BrigadeStack](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aescoffier-labs&type=pullrequests) | `escoffier-labs` | 3 | External Org | CLI validation and JSON diagnostics |
| [Eugenio Enko](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Aeugenioenko&type=pullrequests) | `eugenioenko` | 3 | External OSS | TTT (Terminal Text Tools): terminal stream processing & utility pipelines |
| [Postmortem AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3ALMerikov&type=pullrequests) | `LMerikov` | 3 | External OSS | Pytest discovery cleanup, frontend release-version consistency, and browser export tests across time zones |
| [Agentest](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Asrpadmanabhuni&type=pullrequests) | `srpadmanabhuni` | 3 | External OSS | Agent evaluation traces for hidden instructions and rollback order |
| [PQC Migration Skill](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Asujalmallick&type=pullrequests) | `sujalmallick` | 3 | External OSS | Recognize more key formats, [clarify IPv6 input errors](https://github.com/sujalmallick/pqc-migration-skill/pull/23), and [distinguish probe failures from unsupported TLS](https://github.com/sujalmallick/pqc-migration-skill/pull/43) |
| [Ethan-da-Tech-Wizard](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3AEthan-da-Tech-Wizard&type=pullrequests) | `Ethan-da-Tech-Wizard` | 2 | External OSS | Offline telemetry tests and report output |
| [FINOS](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Afinos&type=pullrequests) | `finos` | 2 | External Org | Architecture-as-Code schema validation & model export |
| [Intel](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aintel&type=pullrequests) | `intel` | 2 | External Org | Dokimi Markdown diagnostics & [LLVM SYCL C++20 header compatibility](https://github.com/intel/llvm/pull/23734) |
| [Lightning AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ALightning-AI&type=pullrequests) | `Lightning-AI` | 2 | External Org | CLI startup portability and [offline imports and help](https://github.com/Lightning-AI/sdk/pull/270) |
| [Harflow and Jsondrift](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3AProstoAndriuha&type=pullrequests) | `ProstoAndriuha` | 2 | External OSS | Header-redaction coverage and [cross-language stdin tests](https://github.com/ProstoAndriuha/jsondrift/pull/12) |
| [Side Hustle Hourly](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Ascrapertweeter3-prog&type=pullrequests) | `scrapertweeter3-prog` | 2 | External OSS | Consistent comparison reports and exit codes; reject zero total hours |
| [Vercel](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Avercel&type=pullrequests) | `vercel` | 2 | External Org | Streamdown table links and Node.js contributor setup |
| [MemWhale](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Awuisabel-gif&type=pullrequests) | `wuisabel-gif` | 2 | External OSS | Version consistency and integration-guide checks |
| [WhoBurnedMore](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Aarhxam&type=pullrequests) | `arhxam` | 1 | External OSS | Privacy documentation for sync and verification |
| [CapSoftware](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ACapSoftware&type=pullrequests) | `CapSoftware` | 1 | External Org | Cap: open-source screen recording & cross-platform audio pipeline |
| [Knockfirst](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3ADio77799&type=pullrequests) | `Dio77799` | 1 | External OSS | Discover translated policy files without crowding out primary policies |
| [ESPnet](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aespnet&type=pullrequests) | `espnet` | 1 | External Org | End-to-end speech processing toolkit documentation & build tests |
| [Sentient](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aexistence-master&type=pullrequests) | `existence-master` | 1 | External Org | Sentient autonomous agent framework coordination |
| [GitHub](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Agithub&type=pullrequests) | `github` | 1 | External Org | GitHub official gitignore template definitions |
| [Loophalt](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aloophalt&type=pullrequests) | `loophalt` | 1 | External Org | Static-analysis detection accuracy |
| [Maester](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Amaester365&type=pullrequests) | `maester365` | 1 | External Org | Maester Microsoft 365 security test framework |
| [OceanBase](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Aoceanbase&type=pullrequests) | `oceanbase` | 1 | External Org | PowerContext distributed database context management |
| [Railtown AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3ARailtownAI&type=pullrequests) | `RailtownAI` | 1 | External Org | Railtracks AI runtime monitoring & diagnostics |
| [repowise](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Arepowise-dev&type=pullrequests) | `repowise-dev` | 1 | External Org | Bind Django function routes through their own URLconf imports |
| [Money Redux](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+user%3Aseud0nym&type=pullrequests) | `seud0nym` | 1 | External OSS | Repository-root commands for schema tests |
| [Snaglet](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Asnaglet-org&type=pullrequests) | `snaglet-org` | 1 | External Org | Consistent literal matching in table searches |
| [Supercorp AI](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Amangeshraut712+org%3Asupercorp-ai&type=pullrequests) | `supercorp-ai` | 1 | External Org | Supergateway Docker runtime upgrade to Node.js 24 |
| **Total** | **51 owners** | **208** | **130 target · 78 other** | **76 repositories** |
<!-- owners:end -->

</details>

<details>
<summary><b>Merge history by month and top five repositories</b></summary>

<!-- progress:start -->
| Month (IST) | Merged PRs |
| --- | ---: |
| 2026-12 | 88 |
| 2026-11 | 76 |
| 2026-10 | 36 |
| 2026-09 | 3 |
| 2026-08 | 3 |
| 2026-07 | 2 |

| Top five upstream repositories | Merged PRs |
| --- | ---: |
| [awslabs/visual-asset-management-system](https://github.com/awslabs/visual-asset-management-system/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 36 |
| [brekkylab/backlot](https://github.com/brekkylab/backlot/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 17 |
| [amd/gaia](https://github.com/amd/gaia/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 12 |
| [awslabs/stickler](https://github.com/awslabs/stickler/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 10 |
| [microsoft/physical-ai-toolchain](https://github.com/microsoft/physical-ai-toolchain/pulls?q=is%3Apr+is%3Amerged+author%3Amangeshraut712) | 8 |
<!-- progress:end -->

</details>

## Benchmarks

These are two recorded experiments from my [AI and machine learning labs](https://github.com/mangeshraut712/ai-ml-portfolio).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-dark.svg?v=20261213a" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-light.svg?v=20261213a" />
    <img alt="Speech F1 of 0.9538 clean and 0.7739 noisy. FAQ retrieval Recall@5 of 1.000 and MRR of 0.981." width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/metrics-dark.svg?v=20261213a" />
  </picture>
</p>

**Speech detection.** I combined speech and silence to label 20 clips frame by frame. The noisy clips cleared the F1 threshold of **0.75** by just **0.0239**. I check that split separately so clean audio can’t mask a regression. [Model card](https://github.com/mangeshraut712/ai-ml-portfolio/blob/89aedf8fed26c9e07b3269af242810ccaae770e5/labs/vad/MODEL_CARD.md) · [CI checks](https://github.com/mangeshraut712/ai-ml-portfolio/blob/89aedf8fed26c9e07b3269af242810ccaae770e5/labs/vad/challenge_pass.py)

**Retrieval.** In my [offline TF-IDF evaluation](https://github.com/mangeshraut712/ai-ml-portfolio/blob/89aedf8fed26c9e07b3269af242810ccaae770e5/labs/llm-eval/RESULTS.md), a relevant document appeared in the top five for all 40 questions across 10 FAQ documents. The ranking scored **0.986** on nDCG@5. I used stub providers and kept the 15 abstention cases separate. [Dataset](https://github.com/mangeshraut712/ai-ml-portfolio/blob/89aedf8fed26c9e07b3269af242810ccaae770e5/labs/llm-eval/DATA_CARD.md) · [Evaluation code](https://github.com/mangeshraut712/ai-ml-portfolio/tree/89aedf8fed26c9e07b3269af242810ccaae770e5/labs/llm-eval)

<details>
<summary><b>Architecture and implementation</b> · streaming, storage and testing</summary>

| Pattern | Where it lives | Evidence |
| --- | --- | --- |
| Ordered, deduplicated streaming + `RESUME` | agent-console | [reorderBuffer.ts](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/reorderBuffer.ts) · [tests](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/__tests__/reorderBuffer.test.ts) |
| Rate limits + circuit breaker | Gravity-SaaS-Agent gateway | [rate-limiter.ts](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/apps/gateway/src/services/rate-limiter.ts) · [circuit-breaker.ts](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/apps/gateway/src/services/circuit-breaker.ts) · [unit tests](https://github.com/mangeshraut712/Gravity-SaaS-Agent/tree/main/tests/unit/gateway) |
| Tenant isolation (RLS) | Gravity-SaaS-Agent | [supabase/schema.sql](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/supabase/schema.sql) |
| MCP-style tools (**simulated**) | Gravity-SaaS-Agent | [mcp-client](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/packages/mcp-client/src/index.ts) |
| Workers AI + optional OpenRouter | Hindai | [hindai-gemma worker](https://github.com/mangeshraut712/Hindai/blob/main/workers/hindai-gemma/src/index.ts) |
| CI gates, live APIs off | ai-ml-portfolio | [ci.yml](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/.github/workflows/ci.yml) (`EVAL_LIVE: "0"`, VAD `challenge_pass.py`) |
| Containers | agent-console · Gravity-SaaS-Agent | [Console](https://github.com/mangeshraut712/agent-console/blob/main/docker-compose.yml) · [Gravity](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/main/docker-compose.yml) |

</details>

<details>
<summary><b>Engineering stack</b> · tools and dependency manifests</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-dark.svg?v=20261213a" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-light.svg?v=20261213a" />
    <img alt="Models, speech processing, retrieval, streaming and web development tools" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/stack-dark.svg?v=20261213a" />
  </picture>
</p>

| Project and manifest | Declared dependencies |
| --- | --- |
| [AI labs](https://github.com/mangeshraut712/ai-ml-portfolio/blob/main/pyproject.toml) | NumPy · webrtcvad · librosa · rank-bm25 · scikit-learn |
| [Agent Console](https://github.com/mangeshraut712/agent-console/blob/main/package.json) | Next.js · React · TypeScript · Turbopack · ws |
| [HindAI](https://github.com/mangeshraut712/Hindai/blob/main/package.json) · [Worker](https://github.com/mangeshraut712/Hindai/tree/main/workers/hindai-gemma) | Next.js · React · Cloudflare Workers AI |
| [Gravity](https://github.com/mangeshraut712/Gravity-SaaS-Agent/tree/main/apps) | Next.js dashboard · Express 4 gateway · Supabase |
| [Portfolio](https://github.com/mangeshraut712/mangeshrautarchive/blob/main/requirements.txt) | FastAPI · Uvicorn · Pydantic · httpx |
| [Career Agent](https://github.com/mangeshraut712/career-agent-pro/blob/main/backend/requirements.txt) | FastAPI · OpenAI SDK · Pydantic |
| [Sarvam Cookbook](https://github.com/mangeshraut712/sarvam-ai-cookbook/blob/main/examples/Realtime_Speech_Captioning/requirements.txt) | Sarvam SDK · Flask-SocketIO · websockets |

</details>

## More projects

### Developer tools

| Project | What you can try |
| --- | --- |
| [Repair Proof](https://github.com/mangeshraut712/repair-proof) | Inspect a proposed fix, compare recorded before-and-after results and export the review. [Watch the 62-second demo](https://github.com/mangeshraut712/repair-proof/releases/tag/v0.2.0-recorded-evidence-demo). |
| [Actions Nurse](https://github.com/mangeshraut712/actions-nurse) | [Replay a CI failure](https://github.com/mangeshraut712/actions-nurse/blob/2912742614013e4b4b924fbabf899ac2c22afee9/docs/historic-ci-case-study.md#offline-cli-replay) and follow the diagnosis back to the original annotation. |
| [Fleet Desk](https://github.com/mangeshraut712/fleet-desk) | Filter open PRs and preview actions offline with sample data. |
| [Document Scanner](https://github.com/mangeshraut712/document-scanner-cv#readme) | Straighten a photographed document in a browser or run the Python scanner locally. |
| [Forge API Platform](https://github.com/mangeshraut712/forge-api-platform#readme) | Run a self-hosted API with scoped keys, quotas, and idempotent writes. |
| [Gravekeeper](https://github.com/mangeshraut712/gravekeeper#readme) | Trace what survives of an abandoned repository or website using archived snapshots. |

### Applications

| Project | What you can do |
| --- | --- |
| [VoteDine](https://github.com/mangeshraut712/VoteDine) | Choose a restaurant together. [Preview the static frontend](https://mangeshraut712.github.io/VoteDine/) or run the full stack locally for voting. |
| [Asset Intelligence Copilot](https://github.com/mangeshraut712/asset-intelligence-copilot) | Ask about an oil well. Local tools compute the figures and the answer cites the records and procedures behind them. |
| [Gravity](https://github.com/mangeshraut712/Gravity-SaaS-Agent) | Run a multi-tenant agent gateway with rate limits, Supabase row policies and simulated tools and channels. |
| [Support agent](https://github.com/mangeshraut712/hiver-spotify-support-agent) | Retrieve similar tickets, draft a reply and inspect the escalation decision in an offline prototype. |
| [Apply Lens](https://github.com/mangeshraut712/apply-lens) | Compare a job posting with captured product pages and turn differences into interview questions. |
| [ThreadPulse Daily](https://github.com/mangeshraut712/ThreadPulse-Daily) | Play a daily word puzzle built for Reddit communities. |
| [Bug Reporting System](https://github.com/mangeshraut712/Bug-Reporting-System) | Track bugs through a React interface backed by Django REST Framework. |
| [Maharashtra Sachet](https://github.com/mangeshraut712/maharashtra-sachet) | Follow Maharashtra alerts drawn from official weather and disaster management feeds. |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261213b" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-light.svg?v=20261213b" />
    <img alt="Research and experiments in mathematics, language models, speech, analytics and health data" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/main/projects-dark.svg?v=20261213b" />
  </picture>
</p>

[Erdős 142](https://github.com/mangeshraut712/erdos142) · [HindAI](https://github.com/mangeshraut712/Hindai) · [CS336 self-study](https://github.com/mangeshraut712/Stanford-CS336) · [Sarvam Cookbook](https://github.com/mangeshraut712/sarvam-ai-cookbook) · [Codex Insights](https://github.com/mangeshraut712/codex-insights#install-insights) · [Vitals.AI](https://github.com/mangeshraut712/Vitals.AI)

## GitHub activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/trajectory-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/trajectory-light.svg" />
    <img alt="GitHub contributions by calendar year since November 2021" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/c8ea460c2d2fda55d42cd2fbed214d2d989f35e1/trajectory-dark.svg" />
  </picture>
</p>

<!-- inventory:start -->
**195 public repositories** · [47 non-forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Afalse&type=repositories) · [148 forks](https://github.com/search?q=user%3Amangeshraut712+is%3Apublic+fork%3Aonly&type=repositories)
<!-- inventory:end -->

<details>
<summary><b>Contribution breakdown and data sources</b></summary>

Figures from the [repository's GitHub snapshot](data/github-snapshot.json), collected **2026-12-13 16:33 UTC**.

| Activity | Count |
| --- | ---: |
| Contribution-calendar total (YTD) | 8,973 |
| Rolling 1-year calendar contributions | 9,348 |
| Commits | 4,912 |
| Pull requests | 2,683 |
| Reviews | 445 |
| Issues | 283 |
| All-time contributions | 10,620 |

Commits, pull requests, reviews, and issues cover 2026 to date. GitHub measures calendar contributions separately.

The banner uses [WhoBurnedMore](https://whoburnedmore.com/u/mrcommando712) for synced token usage and estimated costs. [Usage snapshot](data/whoburnedmore-snapshot.json) · [Refresh workflow](https://github.com/mangeshraut712/mangeshraut712/actions/workflows/neofetch.yml) · [Source notes](docs/PROFILE-AUDIT.md)

</details>

## Writing

- [Nue Health and the design of uncertainty in health data](https://mangeshraut712.github.io/mangeshrautarchive/blog/nue-health-data-ux-trust-2026.html)
- [Building a continuous world in GTA VI](https://mangeshraut712.github.io/mangeshrautarchive/blog/gta-vi-launch-engineering-2026.html)
- [What touch input changes for the MacBook Pro](https://mangeshraut712.github.io/mangeshrautarchive/blog/macbook-pro-touchscreen-proled-xdr-2026.html)

[All posts via RSS](https://mangeshraut712.github.io/mangeshrautarchive/rss.xml)
