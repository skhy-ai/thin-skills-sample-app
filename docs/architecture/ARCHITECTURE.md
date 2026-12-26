# Architecture & Code Graph

Generated: `2026-12-26T10:16:45+00:00` | Modules: **8** | Edges: **1** | Symbols: **30** | Missing Docs: **0** | Orphan Modules: **0**

## Dependency Graph

```mermaid
flowchart LR
  src_app_py["src/app.py"] --> src_mission_py["src/mission.py"]
```

## Modules Index

| Module | Lang | Role / Summary | Lines | Symbols | In | Out |
|---|---|---|---:|---:|---:|---:|
| `.opencode/skills/_shared/vidur_client.py` | python | Thin open-source client shim for calling compiled Vidur skill engines locally. | 111 | 5 | 0 | 0 |
| `.opencode/skills/ai-search-seo-geo/scripts/seo_geo_client.py` | python | Thin open-source client shim for compiled Vidur engine 'ai-search-seo-geo'. | 88 | 2 | 0 | 0 |
| `.opencode/skills/arch-graph-planner/scripts/arch_graph_client.py` | python | Thin open-source client shim for compiled Vidur engine 'arch-graph-planner'. | 88 | 2 | 0 | 0 |
| `.opencode/skills/llm-eval-probe-architect/scripts/eval_probe_client.py` | python | Thin open-source client shim for compiled Vidur engine 'llm-eval-probe-architect'. | 88 | 2 | 0 | 0 |
| `.opencode/skills/repo-history-sanitizer/scripts/repo_sanitize.py` | python | Stdlib-only Git repository sanitizer: detects oversized blobs, secret leaks, and .git/LFS bloat. | 375 | 14 | 0 | 0 |
| `.opencode/skills/scientific-orbital-mechanics/scripts/orbit_client.py` | python | Thin open-source client shim for compiled Vidur engine 'scientific-orbital-mechanics'. | 88 | 2 | 0 | 0 |
| `src/app.py` | python | Sample CLI entrypoint referencing mission helpers. | 15 | 1 | 0 | 1 |
| `src/mission.py` | python | Sample application service module for thin-skills E2E verification. | 19 | 2 | 1 | 0 |

## External APIs & Background Services

_No external HTTP API or IPC service calls detected._

## Orphan Candidates (Confirm Before Deleting)

_No unreferenced orphan modules or functions detected._
