<div align="center">

<img src="assets/banner.svg" width="100%" alt="readme-ai-generator Banner"/>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=A855F7&center=true&vCenter=true&width=680&height=44&lines=Scan%20Local%20Directory%20or%20GitHub%20Repository;Structured%20Claude%20JSON%20-%3E%20Rich%20Terminal%20Preview;Safe%20Temp-Clone%20Cleanup%20%C2%B7%208%20Passing%20Tests" alt="readme-ai-generator Typing Animation"/>

<br/>

[![CI](https://github.com/jadhav-prathamesh/readme-ai-generator/actions/workflows/ci.yml/badge.svg?style=for-the-badge)](https://github.com/jadhav-prathamesh/readme-ai-generator/actions/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-8%20passing-10b981?style=for-the-badge&logo=pytest&logoColor=white)](tests/)
[![Explore the diagram](https://img.shields.io/badge/Explore%20the%20diagram-GitDiagram-6d28d9?style=for-the-badge&logo=mermaid&logoColor=white)](https://gitdiagram.com/jadhav-prathamesh/readme-ai-generator)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![License](https://img.shields.io/badge/License-Apache%202.0-f59e0b?style=for-the-badge)](LICENSE)

<br/>

**Analyze any local directory or GitHub repository, preview the drafted Markdown in your terminal, and save a structured `README.md` using Claude.**

[📐 **Architecture**](#-architecture) &nbsp;·&nbsp;
[⚙️ **Quick Start**](#-quick-start) &nbsp;·&nbsp;
[🔧 **Configuration**](#-configuration) &nbsp;·&nbsp;
[🧪 **Tests**](#-tests) &nbsp;·&nbsp;
[⚠️ **Limitations**](#-limitations)

</div>

---

## 🎯 The Problem

Writing accurate READMEs from scratch takes time — and stale docs drift quickly from real code, dependencies, and CLI flags. `readme-ai-generator` scans a project's directory tree, manifests (`pyproject.toml`, `package.json`, etc.), and sampled source files, requests a structured JSON payload from Claude, renders a rich terminal preview, and writes the final `README.md` after confirmation (or automatically with `--yes`).

---

## 📐 Architecture

```mermaid
flowchart LR
    classDef input fill:#334155,stroke:#94a3b8,color:#ffffff,stroke-width:1.5px
    classDef proc fill:#1d4ed8,stroke:#93c5fd,color:#ffffff,stroke-width:1.5px
    classDef ai fill:#6d28d9,stroke:#c4b5fd,color:#ffffff,stroke-width:2px
    classDef out fill:#047857,stroke:#6ee7b7,color:#ffffff,stroke-width:1.5px

    Target["Local Dir or<br/>GitHub URL"]:::input
    CLI["cli.py<br/>readme-ai CLI"]:::proc
    Ana["project_analyzer.py<br/>Tree, manifests &amp; samples"]:::proc
    Gen["generator.py<br/>Claude JSON → Markdown"]:::ai
    Prev["preview.py<br/>Rich terminal preview"]:::proc
    Out["README.md<br/>(confirm or --yes)"]:::out

    Target --> CLI --> Ana --> Gen --> Prev --> Out
```

---

## ⚙️ Quick Start

```bash
git clone https://github.com/jadhav-prathamesh/readme-ai-generator.git
cd readme-ai-generator

python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"

# Configure API key
cp .env.example .env
# Edit .env and set ANTHROPIC_API_KEY

# Interactive mode (prompts for path, previews, asks before saving)
readme-ai

# Non-interactive mode
readme-ai --target . --output README.md --yes
```

> **Note:** Install directly from GitHub / local source — this package is **not** currently published on PyPI.

### CLI Flags

| Flag | Purpose |
| :--- | :--- |
| `-t`, `--target PATH_OR_URL` | Local directory or GitHub repo URL to analyze |
| `-o`, `--output FILE` | Output Markdown path (default: `README.md`) |
| `-y`, `--yes` | Skip confirmation prompts and overwrite automatically |
| `-V`, `--version` | Print installed `readme-ai` version |

---

## 🔧 Configuration

Copy `.env.example` to `.env`:

| Variable | Required | Default | Purpose |
| :--- | :---: | :--- | :--- |
| `ANTHROPIC_API_KEY` | **Yes** | — | Anthropic API key for Claude |
| `ANTHROPIC_MODEL` | No | `claude-sonnet-4-20250514` | Override Claude model ID (read dynamically at runtime) |
| `ANTHROPIC_BASE_URL` | No | *(Anthropic default)* | Optional custom API base URL / proxy |
| `ANTHROPIC_AUTH_TOKEN` | No | — | Optional proxy auth token |

---

## 🧪 Tests

```bash
python -m pytest tests/ -v
```

Covers local directory analysis, invalid/empty/non-existent target errors, CLI integration (mocked API), Markdown assembly, code-fence stripping, and `ANTHROPIC_MODEL` runtime override (`8 passed`).

---

## 📂 Project Structure

```text
.
├── .github/workflows/ci.yml        # CLI smoke check + pytest (Python 3.12)
├── readme_ai/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py                      # Argparse CLI + safe temp-clone cleanup
│   ├── generator.py                # Anthropic API client + JSON→Markdown builder
│   ├── preview.py                  # Rich terminal Markdown preview
│   └── project_analyzer.py         # Repo cloning, tree scan & manifest sampling
├── tests/
│   ├── test_analyzer.py
│   ├── test_cli.py
│   └── test_generator.py
├── .env.example
├── pyproject.toml                  # Apache-2.0 metadata & readme-ai entrypoint
└── LICENSE                         # Apache License 2.0
```

## ⚠️ Limitations

- **Requires an Anthropic API key** (or compatible proxy) for live generation; tests mock the API call.
- **Not published on PyPI** (install locally via `pip install -e .`).
- **Always review generated docs:** LLM output can misstate project claims if source files are ambiguous — verify badges, metrics, and license lines before committing.

---

<div align="center">

Built by [Prathamesh Jadhav](https://github.com/jadhav-prathamesh) · [LinkedIn](https://www.linkedin.com/in/prathmesh--jadhav) · [Apache 2.0 License](LICENSE)

<sub><em>Inspect manifests and source trees · preview before writing.</em></sub>

</div>
