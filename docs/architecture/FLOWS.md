# Runtime Sequence Flows

## `.opencode/skills/ai-search-seo-geo/scripts/seo_geo_client.py:main`

```mermaid
sequenceDiagram
  participant _opencode_skills_ai_search_seo_geo_scripts_seo_geo_client_py as .opencode/skills/ai-search-seo-geo/scripts/seo_geo_client.py
  participant _opencode_skills__shared_vidur_client_py as .opencode/skills/_shared/vidur_client.py
  _opencode_skills_ai_search_seo_geo_scripts_seo_geo_client_py->>_opencode_skills_ai_search_seo_geo_scripts_seo_geo_client_py: _parse_kv_args() [L27-L58]
  _opencode_skills_ai_search_seo_geo_scripts_seo_geo_client_py->>_opencode_skills__shared_vidur_client_py: run_via_vidur() [L58-L94]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _resolve_client_paths() [L44-L55]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: discover_vidur_url() [L17-L33]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _http_json() [L36-L41]
  Note over _opencode_skills__shared_vidur_client_py,_opencode_skills__shared_vidur_client_py: cycle -> _http_json() [L36-L41]
```

## `.opencode/skills/arch-graph-planner/scripts/arch_graph_client.py:main`

```mermaid
sequenceDiagram
  participant _opencode_skills_arch_graph_planner_scripts_arch_graph_client_py as .opencode/skills/arch-graph-planner/scripts/arch_graph_client.py
  participant _opencode_skills__shared_vidur_client_py as .opencode/skills/_shared/vidur_client.py
  _opencode_skills_arch_graph_planner_scripts_arch_graph_client_py->>_opencode_skills_arch_graph_planner_scripts_arch_graph_client_py: _parse_kv_args() [L27-L58]
  _opencode_skills_arch_graph_planner_scripts_arch_graph_client_py->>_opencode_skills__shared_vidur_client_py: run_via_vidur() [L58-L94]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _resolve_client_paths() [L44-L55]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: discover_vidur_url() [L17-L33]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _http_json() [L36-L41]
  Note over _opencode_skills__shared_vidur_client_py,_opencode_skills__shared_vidur_client_py: cycle -> _http_json() [L36-L41]
```

## `.opencode/skills/llm-eval-probe-architect/scripts/eval_probe_client.py:main`

```mermaid
sequenceDiagram
  participant _opencode_skills_llm_eval_probe_architect_scripts_eval_probe_client_py as .opencode/skills/llm-eval-probe-architect/scripts/eval_probe_client.py
  participant _opencode_skills__shared_vidur_client_py as .opencode/skills/_shared/vidur_client.py
  _opencode_skills_llm_eval_probe_architect_scripts_eval_probe_client_py->>_opencode_skills_llm_eval_probe_architect_scripts_eval_probe_client_py: _parse_kv_args() [L27-L58]
  _opencode_skills_llm_eval_probe_architect_scripts_eval_probe_client_py->>_opencode_skills__shared_vidur_client_py: run_via_vidur() [L58-L94]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _resolve_client_paths() [L44-L55]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: discover_vidur_url() [L17-L33]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _http_json() [L36-L41]
  Note over _opencode_skills__shared_vidur_client_py,_opencode_skills__shared_vidur_client_py: cycle -> _http_json() [L36-L41]
```

## `.opencode/skills/scientific-orbital-mechanics/scripts/orbit_client.py:main`

```mermaid
sequenceDiagram
  participant _opencode_skills_scientific_orbital_mechanics_scripts_orbit_client_py as .opencode/skills/scientific-orbital-mechanics/scripts/orbit_client.py
  participant _opencode_skills__shared_vidur_client_py as .opencode/skills/_shared/vidur_client.py
  _opencode_skills_scientific_orbital_mechanics_scripts_orbit_client_py->>_opencode_skills_scientific_orbital_mechanics_scripts_orbit_client_py: _parse_kv_args() [L27-L58]
  _opencode_skills_scientific_orbital_mechanics_scripts_orbit_client_py->>_opencode_skills__shared_vidur_client_py: run_via_vidur() [L58-L94]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _resolve_client_paths() [L44-L55]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: discover_vidur_url() [L17-L33]
  _opencode_skills__shared_vidur_client_py->>_opencode_skills__shared_vidur_client_py: _http_json() [L36-L41]
  Note over _opencode_skills__shared_vidur_client_py,_opencode_skills__shared_vidur_client_py: cycle -> _http_json() [L36-L41]
```

## `src/app.py:main`

```mermaid
sequenceDiagram
  participant src_app_py as src/app.py
  participant src_mission_py as src/mission.py
  src_app_py->>src_mission_py: MissionTarget() [L9-L14]
  src_app_py->>src_mission_py: compute_summary() [L17-L19]
```
