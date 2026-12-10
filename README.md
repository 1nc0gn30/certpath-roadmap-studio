<p align="center">
  <img src="assets/hero-banner.svg" alt="CertPath Roadmap Studio — Certification Prerequisite DAG Solver, Velocity Simulator & ROI Calculator" width="100%" />
</p>

<h1 align="center">CertPath Roadmap Studio</h1>

<p align="center">Python 3.9+ certification prerequisite DAG solver, career roadmap planner, velocity simulator, and ROI calculator.</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License: MIT" />
  <img src="https://img.shields.io/badge/tests-pytest-yellow?style=flat-square" alt="Tests: pytest" />
  <img src="https://img.shields.io/badge/deps-zero-lightgrey?style=flat-square" alt="Dependencies: zero" />
</p>

| Certifications | Skills indexed | Career roles | MCP tools |
| ---: | ---: | ---: | ---: |
| 137 | 414 | 8 | 12 |

## 30-Second Quickstart

```bash
git clone https://github.com/1nc0gn30/certpath-roadmap-studio.git
cd certpath-roadmap-studio
python3 -m pip install -e ".[dev]"

# Start the loopback web workstation on http://127.0.0.1:8093
certpath serve --host 127.0.0.1 --port 8093
```

No install? Run from a source checkout:

```bash
PYTHONPATH=src python3 -m certpath_roadmap_studio.cli serve --port 8093
```

Then open `http://127.0.0.1:8093` in a browser. The UI is a Google Material 3 workstation served from `public/`.

## What It Does

`certpath-roadmap-studio` models IT, cloud, DevOps, AI, and offensive/defensive security certifications as a directed acyclic graph (DAG). It computes topologically sorted prerequisite chains, lists downstream credentials unlocked by an exam, generates phased career study roadmaps for a weekly study budget, runs Monte Carlo completion-date simulations, calculates financial return on investment (exam cost plus study-hour cost versus salary change), and exports roadmaps to Mermaid `flowchart`, ASCII trees, Markdown, and JSON-LD.

```mermaid
flowchart LR
    Catalog[catalog.py] --> DAG[dag_engine.py]
    DAG --> Planner[roadmap_planner.py]
    Planner --> Sim[velocity_simulator.py]
    Planner --> ROI[roi_calculator.py]
    Planner --> Export[matrix_exporter.py]
    Catalog --> MCP[mcp_server.py]
    DAG --> MCP
    Planner --> UI[ui_server.py :8093]
    Sim --> UI
    ROI --> UI
    CLI[cli.py] --> Catalog
    CLI --> UI
    CLI --> MCP
```

## CLI

Installed entry points: `certpath`, `certpath-studio`, and `certpath-roadmap-studio`.

| Command | Purpose |
| :--- | :--- |
| `certpath search --query "kubernetes" --format json` | Search catalog by keyword, provider, level, or category |
| `certpath prereqs aws-solutions-architect-pro` | Ordered prerequisite chain for one certification |
| `certpath unlocked comptia-security-plus` | Downstream credentials unlocked by one certification |
| `certpath plan --role cloud-architect --hours 10 --format json` | Phased career roadmap for a role and weekly budget |
| `certpath compare oscp cissp` | Side-by-side cost, hours, difficulty, and skills |
| `certpath simulate --role cybersecurity-analyst --hours 12` | Monte Carlo velocity timeline with P10/P50/P90 dates |
| `certpath roi aws-solutions-architect-associate` | Net ROI, salary change, and payback months |
| `certpath overlap comptia-security-plus cissp` | Skill overlap and study-hour savings between two certs |
| `certpath mermaid --category "Cyber Security"` | Mermaid `flowchart` export of a subgraph |
| `certpath tree oscp` | ASCII prerequisite tree |
| `certpath stats` | Catalog counts and DAG cycle check |
| `certpath roles` | List of the 8 career role templates |
| `certpath serve --host 127.0.0.1 --port 8093` | Google Material 3 web workstation on loopback port 8093 |
| `certpath mcp` | stdio Model Context Protocol server (JSON-RPC 2.0) |
| `certpath test` | Built-in self-verification checks |
| `certpath diagnostics` | Runtime health and DAG verification report |

On ZothOS v3.4.0 workstations, `certpath` is symlinked in `/usr/local/bin/certpath`:

```bash
certpath stats
certpath web       # Starts http://127.0.0.1:8093
certpath desktop   # Launches the Electron workstation shell
```

## HTTP API

Base URL when serving: `http://127.0.0.1:8093`. Default port `8093` is set in `server.py`, `bin/certpath.js`, `package.json` (`start`), and `src/certpath_roadmap_studio/ui_server.py`.

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/health`, `/api/health`, `/api/diagnostics` | Health status, catalog size, DAG cycle check |
| `GET` | `/api/catalog` | Filter certifications (`q`, `provider`, `level`, `category`) |
| `GET` | `/api/stats` | Catalog summary and provider counts |
| `GET` | `/api/roles` | Career role templates |
| `GET` | `/api/mermaid` | Mermaid diagram (`category`, `direction`) |
| `GET` / `POST` | `/api/plan` | Phased study roadmap |
| `GET` / `POST` | `/api/compare` | Certification comparison |
| `POST` | `/api/search` | Structured certification search |
| `GET` / `POST` | `/api/simulate-velocity` | Study timeline simulation |
| `GET` / `POST` | `/api/roi` | ROI and payback analysis |
| `GET` / `POST` | `/api/overlap` | Pairwise skill-transfer calculation |
| `GET` / `POST` | `/api/valuation` | Portfolio valuation for a cert list |

## Model Context Protocol

The Model Context Protocol (MCP) server runs over stdio and exposes 12 tools. Add it to an MCP client:

```json
{
  "mcpServers": {
    "certpath-roadmap-studio": {
      "command": "certpath",
      "args": ["mcp"]
    }
  }
}
```

| MCP Tool | Purpose |
| :--- | :--- |
| `certpath_search` | Filter certifications by query, provider, tier, category, or skill |
| `certpath_resolve_prereqs` | Ordered prerequisite chains and unlocked credentials |
| `certpath_plan_career` | Phased study plan for a role or target certification set |
| `certpath_compare` | Compare cost, hours, difficulty, and skills |
| `certpath_export_dag` | Export Mermaid `flowchart`, ASCII tree, Markdown, or JSON-LD |
| `certpath_roles` | List career role blueprints and target stacks |
| `certpath_catalog_stats` | Catalog counts, provider distribution, cycle check |
| `certpath_simulate_velocity` | Monte Carlo simulations with P10/P50/P90 dates |
| `certpath_calculate_roi` | Net ROI, salary change, break-even months |
| `certpath_skill_overlap` | Overlap and study-hour savings between two certifications |
| `certpath_portfolio_valuation` | Combined value and domain coverage of a cert list |
| `certpath_diagnostics` | Host runtime health and DAG verification status |

<details>
<summary>Repository layout</summary>

```text
src/certpath_roadmap_studio/
├── catalog.py             # Certification catalog (providers, exam codes, levels, skills, hours)
├── dag_engine.py          # Topological sort, prerequisite closure, cycle detector, unlock graph
├── roadmap_planner.py     # Role-based phased planner (Cloud Architect, Red Team, DevSecOps, ML Eng, etc.)
├── velocity_simulator.py  # Monte Carlo study-velocity and completion-window simulator
├── roi_calculator.py      # ROI, payback period, Jaccard skill overlap, portfolio valuation
├── matrix_exporter.py     # Mermaid flowchart, ASCII tree, Markdown guide, JSON-LD emitters
├── mcp_server.py          # JSON-RPC 2.0 stdio MCP server with 12 roadmap and ROI tools
├── ui_server.py           # Loopback HTTP API and workstation server (127.0.0.1:8093)
└── cli.py                 # Unified CLI entry point (`certpath` / `certpath-roadmap-studio`)
bin/certpath.js             # Node launcher: web UI, Electron shell, CLI pass-through
server.py                   # Python launcher for the loopback server (default port 8093)
public/                     # Static workstation assets served by ui_server.py
tests/                      # pytest suite (catalog, DAG, planner, ROI, MCP, UI server)
```

</details>

## Testing & Verification

```bash
# Run the pytest test suite
python3 -m pytest -q

# Run internal CLI self-verification
certpath test

# Scan repository with gitleaks
gitleaks detect --source . --no-banner --redact
```

## Support

CertPath Roadmap Studio is free and open-source software. Optional community support is available via [Buy Us a Coffee (Stripe)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X). Dossier: [Zoth Studio v2](https://zoth.nullai.tech/tools/certpath-roadmap-studio).

## License

MIT License — Copyright (c) 2026 [1nc0gn30](https://1nc0gn30.si) (`@1nc0gn30`), Neal Frazier Tech, and [NullAI Platform](https://nullai.tech). See [LICENSE](LICENSE) for full text.
