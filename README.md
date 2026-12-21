# I build developer tools for reliable CI and AI infrastructure

I’m **Mangesh Raut**. I turn hard-to-reproduce failures into tests you can rerun.

<details>
<summary>Contact, portfolio and profile artwork</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/banner-light.svg" />
    <img alt="Mangesh Raut · Software engineer working on applied AI and developer tools · Open to work" width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/banner-dark.svg" />
  </picture>
</p>

<p align="center">
  <a href="https://mangeshraut712.github.io/"><img src="https://img.shields.io/badge/Portfolio-0071E3?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" /></a>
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

</details>

## Featured projects

**Actions Nurse** · CI logs can bury errors. I built a CLI that finds the same pytest failure on line 2 across three line endings. [Replay it offline](docs/case-studies/actions-nurse.md).

**Codex Insights** · To avoid double counting, I split usage by agent in this continuation of cosformula’s Codex Session Insights. A [synthetic test](https://github.com/mangeshraut712/codex-insights/blob/8c51dae67799f1d575c9b459f920113b873f8d21/test/usage.test.js#L153-L168) shows 100 tokens for the main agent and 300 for workers.

**ML Field Notes** · A top-five score can hide a worse first result. I built an [offline ranking test for 40 questions](https://github.com/mangeshraut712/ai-ml-portfolio/blob/da414636225c27d8918be68679dada218185c4ed/labs/llm-eval/README.md#compare-retrieval-at-equal-cutoffs). On the bias–variance question, reranking pushed the relevant FAQ from first to second.

### Merged upstream · Google ADK Go

OpenAI requests dropped code and output from Gemini history. In [PR #1956](https://github.com/google/adk-go/pull/1956), I preserved both as text. The [regression test](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/completions/request_test.go#L160-L225) checked the serialized Chat Completions JSON for one `assistant` message with exactly two fenced blocks, `print(1)` followed by `1`.

[Try my Merge Guide](https://github.com/mangeshraut712/mangeshs-merge-guide/blob/main/docs/walkthrough.md) · [Read the case studies](#case-studies)

<p align="center">
  <a href="#featured-projects">Projects</a> ·
  <a href="#engineering">Engineering</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#research-and-learning">Research</a> ·
  <a href="#open-source-contributions">Open source</a> ·
  <a href="#writing">Writing</a>
</p>

<details>
<summary>More browser demos and developer tools</summary>

Open any preview to try the app. Each source link goes to its GitHub repository.

| **Gravity** · Gateway simulator | **DocScanner** · Computer vision |
| :--- | :--- |
| [![Open Gravity’s interactive message gateway](docs/homepages/Gravity-SaaS-Agent.jpg)](https://mangeshraut712.github.io/Gravity-SaaS-Agent/) | [![Open DocScanner’s perspective correction workspace](docs/homepages/document-scanner-cv.jpg)](https://mangeshraut712.github.io/document-scanner-cv/) |
| Raise a tenant’s request rate and watch the gateway split incoming messages into admitted and rate-limited traffic. [Source](https://github.com/mangeshraut712/Gravity-SaaS-Agent) | Straighten a tilted page by moving its four corners. Try a sample or process a photo in your browser. [Source](https://github.com/mangeshraut712/document-scanner-cv) |
| **Cubey** · 3D puzzle lab | **Hind AI** · Reading library |
| [![Open Cubey’s interactive 3×3 practice board](docs/homepages/ai-rubiks-cube.jpg)](https://mangeshraut712.github.io/ai-rubiks-cube/) | [![Open the Hind AI digital library](docs/homepages/Hindai.jpg)](https://mangeshraut712.github.io/Hindai/) |
| Scramble a 3×3 cube and practice face turns, or switch to the 2×2 lab to compare search algorithms. [Source](https://github.com/mangeshraut712/ai-rubiks-cube) | Browse the reading shelf, open a sacred text and switch the interface to Marathi. [Source](https://github.com/mangeshraut712/Hindai) |

### Developer tools

[Explore the three skills](https://mangeshraut712.github.io/mangeshs-merge-guide/) or start with a task.

| Task | Tool |
| :--- | :--- |
| Turn a reviewer’s comment into a regression test and a patch. | [Install Merge Guide](https://github.com/mangeshraut712/mangeshs-merge-guide/blob/a28cd0bdccbd0f45b06f81f6a9ab2505905d989e/docs/installer.md) |
| Find recurring patterns in local Codex sessions and choose what to share. | [Install Codex Insights](https://github.com/mangeshraut712/codex-insights#install-insights) |
| Trace a failed CI job back to the annotation that explains it. | [Replay a failure with Actions Nurse](https://github.com/mangeshraut712/actions-nurse/blob/2912742614013e4b4b924fbabf899ac2c22afee9/docs/historic-ci-case-study.md#offline-cli-replay) |

</details>

## Engineering

### Case studies

- **Actions Nurse** · [Why did the CLI find the failing test and then crash?](docs/case-studies/actions-nurse.md) I replayed the same two lines with three different line endings. [PR #53](https://github.com/mangeshraut712/actions-nurse/pull/53) · [Follow-up fix](https://github.com/mangeshraut712/actions-nurse/commit/415dae46b2f77ca430bc68c2962109d46b0d2a32)
- **Google ADK Go** · [How did a stream deadlock with a sibling tool?](docs/case-studies/google-adk-go.md) I turned a reviewer’s mutex example into a regression test. [PR #1980](https://github.com/google/adk-go/pull/1980)
- **AWS Stickler** · [Why did two decimals match only inside a set?](docs/case-studies/aws-stickler.md) I tested where exact comparison should preserve text, type and nesting. [PR #716](https://github.com/awslabs/stickler/pull/716)

### What happens when a client retries a write?

I built [ForgeAPI](https://mangeshraut712.github.io/forge-api-platform/) around a common failure. The server creates a task, but the connection drops before the client receives the response. A retry with the same key and payload should return the original task.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/forge-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/forge-light.svg" />
    <img alt="Fastify checks access and Redis quotas. Prisma checks the project and key in PostgreSQL. A new request creates a task, a retry replays it and a changed body returns 409." width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/forge-light.svg" />
  </picture>
</p>

The tricky case is two requests arriving together. If both try to save the same key, the losing transaction rolls back and reads the winner’s response. The key belongs to a project, so two projects can use the same value independently.

[Transaction logic](https://github.com/mangeshraut712/forge-api-platform/blob/37cf008e7eb3d2d25101f02b4b738206d0b79d64/apps/api/src/services/idempotency-service.ts#L39) · [Replay and conflict tests](https://github.com/mangeshraut712/forge-api-platform/blob/37cf008e7eb3d2d25101f02b4b738206d0b79d64/apps/api/src/routes/v1/todos.test.ts#L385-L416) · [System design](https://github.com/mangeshraut712/forge-api-platform/blob/37cf008e7eb3d2d25101f02b4b738206d0b79d64/docs/architecture.md)

### What if messages arrive out of order?

In [Incident Desk](https://mangeshraut712.github.io/agent-console/), when messages arrive as `1 → 3 → 3 → 2`, the [reorder buffer](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/reorderBuffer.ts) emits `1`, holds `3` once, then releases `2` and `3` together. [See the tests](https://github.com/mangeshraut712/agent-console/blob/main/src/lib/__tests__/reorderBuffer.test.ts).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/sequence-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/sequence-light.svg" />
    <img alt="Ignore duplicates and emit consecutive messages. At the default 200-message limit, only a new highest sequence number replaces the lowest buffered one." width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/9dcf4e7a4cbdfe5ee7df6676ce0f160ee8bcb89d/sequence-dark.svg" />
  </picture>
</p>

<details>
<summary>More implementation evidence</summary>

Gravity’s gateway and database code provide three examples. These links show the implementation and its unit tests; they do not establish the configuration of a deployed service.

| Behavior | Code and evidence |
| :--- | :--- |
| Per-user, per-tier token buckets | [Rate limiter](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/30819582cc5a26509f2d9b719d9fb5a777a94f2b/apps/gateway/src/services/rate-limiter.ts) · [Limit and refill tests](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/30819582cc5a26509f2d9b719d9fb5a777a94f2b/tests/unit/gateway/rate-limiter.test.ts) |
| Stop calls after repeated failures; probe recovery | [Circuit breaker](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/30819582cc5a26509f2d9b719d9fb5a777a94f2b/apps/gateway/src/services/circuit-breaker.ts) · [State and timeout tests](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/30819582cc5a26509f2d9b719d9fb5a777a94f2b/tests/unit/gateway/circuit-breaker.test.ts) |
| Restrict database rows to their owners | [Row-level policies](https://github.com/mangeshraut712/Gravity-SaaS-Agent/blob/30819582cc5a26509f2d9b719d9fb5a777a94f2b/supabase/schema.sql) use the authenticated user and ownership relationships. |

</details>

## Benchmarks

### Speech and retrieval

I test speech detection under noise and retrieval against a fixed set of questions in my [AI and machine learning labs](https://github.com/mangeshraut712/ai-ml-portfolio).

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
<summary>Reproduce the AI-lab checks</summary>

Requires Git, Make and Python 3.11. Installation downloads dependencies; the VAD check fetches public audio samples if they are absent. The evaluation uses stub providers and needs no model API key.

```sh
git clone https://github.com/mangeshraut712/ai-ml-portfolio.git
cd ai-ml-portfolio
git checkout 1e8285d812cdfdb5c2695e43043c73f299a46813
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make verify-all
```

The [Makefile](https://github.com/mangeshraut712/ai-ml-portfolio/blob/1e8285d812cdfdb5c2695e43043c73f299a46813/Makefile) runs NumPy ML tests, evaluation smoke tests, the VAD acceptance gate and offline retrieval evaluation. This checks that revision locally; it does not test live model providers or establish an upstream merge.

</details>

### How I evaluate decisions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/reviews-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/reviews-light.svg" />
    <img alt="Repair Proof accepted 12 repairable cases and rejected 8 unsafe cases. In a separate hand review of 21 Copilot turns, 16 were correct, 2 mostly correct and 3 required judgment." width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/reviews-light.svg" />
  </picture>
</p>

**[Repair Proof](https://mangeshraut712.github.io/repair-proof/)** checks whether a proposed change meets a review policy. The [replay report](https://github.com/mangeshraut712/repair-proof/blob/fd8a9fa7825dd4ac299d2ebf159e0bad7d30c5b5/docs/evaluation-all.json) uses synthetic cases, including visible holdouts. It runs neither a model nor the proposed code, so it can’t establish whether a patch fixes the bug. [Watch the 62-second recorded demo](https://github.com/mangeshraut712/repair-proof/releases/tag/v0.2.0-recorded-evidence-demo): it replays historical evidence for named synthetic fixtures and labels current execution **NOT RUN**.

**[Asset Intelligence Copilot](https://mangeshraut712.github.io/asset-intelligence-copilot/)** answers questions about well records. When asked which well produced the most oil, it declined because the records showed production status without volumes. The card uses my [original submission review](https://github.com/mangeshraut712/asset-intelligence-copilot/blob/c78da43888a280e3a72a8a889142cf1555b9c408/docs/results.md#post-submission-changes), before I revised five answers.

## Research and learning

### Does a bigger model always help at a fixed compute budget?

In my [CS336 self-study](https://github.com/mangeshraut712/Stanford-CS336/blob/37fcad8c3b8b5a6a24fa09259648207196bdb51e/assignments/assignment3-scaling/artifacts/experiment_log.md), I compared eight model sizes at each of nine compute budgets. Each column shows one budget. The blue line connects the lowest observed loss in each column.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/scaling-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/scaling-light.svg" />
    <img alt="Across nine compute budgets, the lowest observed final loss falls from 5.90 at 6 × 10¹⁸ FLOPs to 3.77 at 3 × 10²¹ FLOPs. Each column contains eight observations." width="820" src="https://raw.githubusercontent.com/mangeshraut712/mangeshraut712/ae830a60acb26588ea7f85c4fef141aa0140a8b4/scaling-light.svg" />
  </picture>
</p>

At the smallest budget, the **762M** model had lower loss than the **1.2B** model (5.90 versus 5.98). The experiment uses the assignment’s supplied curves. I recomputed the minima from those observations without running hosted training.

[72 observations](https://github.com/mangeshraut712/Stanford-CS336/blob/37fcad8c3b8b5a6a24fa09259648207196bdb51e/assignments/assignment3-scaling/data/isoflops_curves.json) · [Analysis script](https://github.com/mangeshraut712/Stanford-CS336/blob/37fcad8c3b8b5a6a24fa09259648207196bdb51e/assignments/assignment3-scaling/scripts/analyze_isoflops.py) · [Selected models](https://github.com/mangeshraut712/Stanford-CS336/blob/37fcad8c3b8b5a6a24fa09259648207196bdb51e/assignments/assignment3-scaling/artifacts/isoflops_compute_optimal.json)

| Question | Experiment |
| :--- | :--- |
| How many numbers from 1 to 9 can you choose without forming a three-term arithmetic progression? | [Erdős #142](https://mangeshraut712.github.io/erdos142/) · Try the nine-number experiment and see why the general question remains open. |
| Did an image edit follow the prompt while preserving the rest of the scene? | [PicoTuri EditJudge](https://mangeshraut712.github.io/PicoTuri-EditJudge/) · Compare the source, the edit and the scoring metrics. |

## Open-source contributions

<details>
<summary>Verified upstream merges, five fixes and the target organizations</summary>

<!-- merges:start -->
As of 21 December 2026 (IST), the public ledger records [239 verified upstream merges](data/oss-scoreboard.json). **146** of those merges span **22 of 26 target groups**.

| Progress | Achieved | Goal |
| :--- | ---: | ---: |
| Target organizations · merged PRs | 146 | 200 |
| 2026 GitHub contributions | 11,138 | 13,000 |

The [GitHub contribution calendar](https://github.com/users/mangeshraut712/contributions?from=2026-01-01&to=2026-12-31) counts activity across GitHub (2026-12-21 UTC). Each group in the target table links to its latest merge.
<!-- merges:end -->

<details>
<summary>How contributions are counted</summary>

The target table counts distinct public PRs authored by me and merged into repositories owned by the GitHub owners in the [target-group ledger](data/oss-scoreboard.json). Owners are grouped under one organization label; for example, Google includes `google-deepmind` and LG includes `webosose`. Each PR counts once, using its ID, canonical URL, merge timestamp and merge commit.

Self-owned repositories and PRs outside the configured target owners do not count toward this target goal. Open, approved and closed-unmerged PRs do not count as merges. The ledger also holds a broader upstream inventory with its own exclusions; that total is separate from the target table. These are authored merged PRs, not a separate audit of who clicked Merge. GitHub calendar contributions measure activity and are a different metric.

[Counting and reconciliation code](scripts/sync_oss.py) · [Scope and evidence checks](tests/test_oss_scoreboard.py)

</details>

### Five fixes that reached upstream

| Project | Failure and fix |
| :--- | :--- |
| [Google · ADK-Go](https://github.com/google/adk-go/pull/1956) | Code disappeared when replaying model history. [Preserved code and output in their original order.](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/adk-go-history.html)  [Chat Completions tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/completions/request_test.go) · [Responses tests](https://github.com/google/adk-go/blob/ded357e351dee44c023398a49d314aa326a59c94/model/openaimodel/internal/responses/request_test.go) |
| [Microsoft · Semantic Kernel](https://github.com/microsoft/semantic-kernel/pull/14668) | The URL check and HTTP client interpreted paths differently. [Aligned validation with the path the client sends.](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/semantic-kernel-url-policy.html)  [Validator tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_server_url_validator.py) · [Runner tests](https://github.com/microsoft/semantic-kernel/blob/356acb66538a3f0f701a15105304c5c95428e51d/python/tests/unit/connectors/openapi_plugin/test_openapi_runner.py) |
| [AWS Labs · PostgreSQL MCP](https://github.com/awslabs/mcp/pull/4846) | The first query could use a closed event loop. [Moved connection checks and cleanup into the server lifespan.](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/postgres-mcp-event-loop.html)  [Regression tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_server_error_handling.py) · [Cleanup tests](https://github.com/awslabs/mcp/blob/730add86aba3bec19f820ae501462059d25af33a/src/postgres-mcp-server/tests/test_db_connection_map.py) |
| [IBM · Alchemy Logging](https://github.com/IBM/alchemy-logging/pull/807) | Wider goroutine IDs shifted log columns. [Tracked the widest ID atomically.](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/alchemy-go-log-headers.html)  [Regression tests](https://github.com/IBM/alchemy-logging/blob/c22f4d658b2eaa96654a2508cdd0fd8b039d68ca/src/go/alog/alog_test.go) |
| [Salesforce · AgentScript](https://github.com/salesforce/agentscript/pull/106) | A tool action could swallow the next topic transition. [Preserved the handoff in compiler output.](https://mangeshraut712.github.io/mangeshrautarchive/case-studies/agentscript-topic-handoff.html)  [Conditionals tests](https://github.com/salesforce/agentscript/blob/22fc597122db8c0bfc5f5e5e6d1f91645080c26f/packages/compiler/test/conditionals.test.ts) |

### Target organizations

<!-- targets:start -->
| Merged PRs per group | Target organizations · latest merge |
| ---: | :--- |
| 57 | [Amazon/AWS](https://github.com/awslabs/visual-asset-management-system/pull/2431) |
| 17 | [Microsoft](https://github.com/microsoft/powerquery-language-services/pull/444) |
| 12 | [AMD](https://github.com/amd/gaia/pull/9882) |
| 8 | [Apple](https://github.com/apple/pkl-intellij/pull/294) |
| 7 | [Adobe](https://github.com/adobe/react-spectrum/pull/10841) · [NVIDIA](https://github.com/NVIDIA/cudaq-pulse/pull/1029) |
| 5 | [Google](https://github.com/google/adk-go/pull/2972) · [IBM](https://github.com/carbon-design-system/carbon/pull/24312) · [Salesforce](https://github.com/salesforce/zana/pull/1029) |
| 4 | [Sarvam AI](https://github.com/sarvamai/sarvam-ai-cookbook/pull/258) |
| 3 | [Walmart](https://github.com/walmartlabs/concord/pull/1428) |
| 2 | [Comcast](https://github.com/Comcast/fishymetrics/pull/192) · [Intel](https://github.com/intel/llvm/pull/23734) · [LG](https://github.com/fosslight/fosslight_util/pull/334) · [Netflix](https://github.com/Netflix/vmaf/pull/1712) · [Vercel](https://github.com/vercel/streamdown/pull/792) |
| 1 | [GitHub](https://github.com/github/gitignore/pull/4942) · [Meta](https://github.com/meta/lexical/pull/9707) · [Moonshot AI](https://github.com/MoonshotAI/kimi-code/pull/2416) · [OpenAI](https://github.com/openai/codex-security/pull/754) · [Samsung](https://github.com/Samsung/CredSweeper/pull/997) · [Supabase](https://github.com/supabase/pg-toolbelt/pull/743) |
<!-- targets:end -->

<details>
<summary>First-merge watchlist</summary>

<!-- watchlist:start -->
#### First-merge watchlist

**66 open PRs** across groups awaiting their first merge. Select a count to see the live list.

| Target group | Open PRs and examples |
| :--- | :--- |
| **Cisco** | [23 open](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3ACiscoDevNet+org%3ACiscoTestAutomation+org%3Acisco+org%3Acisco-open&type=pullrequests)<br>[terraform-provider-aci #1525](https://github.com/CiscoDevNet/terraform-provider-aci/pull/1525) · [genieparser #1010](https://github.com/CiscoTestAutomation/genieparser/pull/1010) · [mlspp #477](https://github.com/cisco/mlspp/pull/477) · [otelify.sh #17](https://github.com/cisco-open/otelify.sh/pull/17) |
| **SpaceX / xAI** | [19 open](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Axai-org+org%3Axdevplatform+org%3Aanysphere+org%3Acursor&type=pullrequests)<br>[x-algorithm #265](https://github.com/xai-org/x-algorithm/pull/265) · [chat-xdk #78](https://github.com/xdevplatform/chat-xdk/pull/78) · [priompt #31](https://github.com/anysphere/priompt/pull/31) · [plugins #1195](https://github.com/cursor/plugins/pull/1195) |
| **Anthropic** | [13 open](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Aanthropics&type=pullrequests)<br>[claude-agent-sdk-python #1536](https://github.com/anthropics/claude-agent-sdk-python/pull/1536) |
| **JPMorgan Chase** | [11 open](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amangeshraut712+org%3Ajpmorganchase&type=pullrequests)<br>[jupyter-fs #409](https://github.com/jpmorganchase/jupyter-fs/pull/409) |
<!-- watchlist:end -->

</details>

</details>

## Writing

| Topic | Essay |
| --- | --- |
| Data visualization | [Nue Health and the design of uncertainty in health data](https://mangeshraut712.github.io/mangeshrautarchive/blog/nue-health-data-ux-trust-2026.html) |
| Game systems | [Building a continuous world in GTA VI](https://mangeshraut712.github.io/mangeshrautarchive/blog/gta-vi-launch-engineering-2026.html) |
| Interaction design | [What touch input changes for the MacBook Pro](https://mangeshraut712.github.io/mangeshrautarchive/blog/macbook-pro-touchscreen-proled-xdr-2026.html) |

[Repository guide](REPOSITORY_GUIDE.md) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md)
