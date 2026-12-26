# Graph-Guided Code Review Triage

Generated: `2026-12-26T10:16:46+00:00` | **What to Fix:** 6 | **What NOT to Fix:** 8

## What to Fix (Actionable Targets)

### `parse_errors` (0)
- _None_

### `import_cycles` (0)
- _None_

### `oversized_modules` (0)
- _None_

### `untested_hotspots` (0)
- _None_

### `missing_docstrings` (6)
- **[Docs]** `.opencode/skills/_shared/vidur_client.py` (`L97-L107`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_
- **[Docs]** `.opencode/skills/ai-search-seo-geo/scripts/seo_geo_client.py` (`L61-L84`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_
- **[Docs]** `.opencode/skills/arch-graph-planner/scripts/arch_graph_client.py` (`L61-L84`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_
- **[Docs]** `.opencode/skills/llm-eval-probe-architect/scripts/eval_probe_client.py` (`L61-L84`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_
- **[Docs]** `.opencode/skills/repo-history-sanitizer/scripts/repo_sanitize.py` (`L323-L371`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_
- **[Docs]** `.opencode/skills/scientific-orbital-mechanics/scripts/orbit_client.py` (`L61-L84`): Missing tier-1/2 symbol docstring / why-comment (tier-3 exempt symbols excluded) -> _Add tier-appropriate docstrings/why-comments per documentation-and-adrs §Docstring Tiers (or confirm deletion if unused/orphan)_

### `orphan_candidates` (0)
- _None_

## What NOT to Fix (Do Not Touch / Already Healthy)

### `declared_roots` (7)
- `.opencode/skills/_shared/vidur_client.py`: Declared root, test, entrypoint, or route handler
- `.opencode/skills/ai-search-seo-geo/scripts/seo_geo_client.py`: Declared root, test, entrypoint, or route handler
- `.opencode/skills/arch-graph-planner/scripts/arch_graph_client.py`: Declared root, test, entrypoint, or route handler
- `.opencode/skills/llm-eval-probe-architect/scripts/eval_probe_client.py`: Declared root, test, entrypoint, or route handler
- `.opencode/skills/repo-history-sanitizer/scripts/repo_sanitize.py`: Declared root, test, entrypoint, or route handler
- `.opencode/skills/scientific-orbital-mechanics/scripts/orbit_client.py`: Declared root, test, entrypoint, or route handler
- `src/app.py`: Declared root, test, entrypoint, or route handler

### `ignored_directories` (0)
- _None_

### `dynamic_hooks` (1)
- `src/mission.py`: Framework/route/CLI hook (dataclass)

### `healthy_unchanged` (0)
- _None_
