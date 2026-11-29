<div style="text-align: center; margin: 2rem 0; padding-bottom: 1rem; border-bottom: 1px solid #e9ebec;">
  <a href="https://aminblm.github.io/ai_systems_design_from_scratch/" class="btn" style="margin: 0.25rem; padding: 0.6rem 1rem; font-weight: normal; font-size: 0.9rem; background-color: #24292e; border-color: #24292e;">🏠 Documentation Hub</a>
  <a href="https://aminblm.github.io/ai_systems_design_from_scratch/blog" class="btn" style="margin: 0.25rem; padding: 0.6rem 1rem; font-weight: normal; font-size: 0.9rem; background-color: #24292e; border-color: #24292e;">📝 Engineering Blog</a>
  <a href="https://github.com/aminblm/ai_systems_design_from_scratch" class="btn" style="margin: 0.25rem; padding: 0.6rem 1rem; font-weight: normal; font-size: 0.9rem; background-color: #24292e; border-color: #24292e;">💻 GitHub Repository</a>
</div>

# AI Systems Design From Scratch 

[![Python Version](https://img.shields.io/badge/python-3.14.5-blue?logo=python&logoColor=white&style=flat-square)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/dependencies-zero--mandate-success?style=flat-square)](#the-zero-dependency-mandate)
[![License](https://img.shields.io/badge/license-MIT-red?style=flat-square)](https://opensource.org/licenses/MIT)

[![GitHub Pages Deployment](https://img.shields.io/github/actions/workflow/status/aminblm/ai_systems_design_from_scratch/pages%2Fpages-build-deployment?label=docs%20deployment&logo=github&style=flat-square)](https://github.com/aminblm/ai_systems_design_from_scratch/actions)
[![System Modules Count](https://img.shields.io/badge/implemented%20systems-17%20Total-blueviolet?style=flat-square)](#matrix-of-technologies)
[![Architecture Framework](https://img.shields.io/badge/platform-GitHub%20Pages%20%2B%20Jekyll%20Pages%20%2B%20Python-orange?logo=jekyll&logoColor=white&style=flat-square)](https://github.com/aminblm/ai_systems_design_from_scratch)

<a href="https://www.producthunt.com/products/ai-systems-design-from-first-principles?embed=true&amp;utm_source=badge-featured&amp;utm_medium=badge&amp;utm_campaign=badge-ai-systems-design-from-first-principles" target="_blank" rel="noopener noreferrer"><img alt="AI Systems Design From First Principles - An implementation of AI Systems Design From First Principles | Product Hunt" width="250" height="54" src="https://api.producthunt.com/widgets/embed-image/v1/featured.svg?post_id=1173628&amp;theme=dark&amp;t=1781635927239"></a>

> *(Star⭐ our Repo)*

<a href="https://linktr.ee/aminboulouma" 
   target="_blank" 
   rel="noopener noreferrer" 
   class="btn-primary" 
   style="display: inline-block; padding: 0.75rem 1.5rem; background-color: #000000; color: #ffffff; text-decoration: none; font-weight: bold; border-radius: 4px; transition: background-color 0.2s ease;">
   Connect with Amin Boulouma Official
</a>

---

A zero-dependency implementation of AI components and enterprise system design patterns, built from first principles. Simple, lightweight, and transparent.

> **What I cannot create, I do not understand.** — Richard Feynman

**Author:** Amin Boulouma, *Software Engineer*

## Why

This codebase works as both a lean MVP builder and a local infrastructure foundation. It removes framework overhead (dependencies, configuration) while keeping architectural rigor: a private cloud on a laptop.

- **Sandboxed:** suited to offline-first, edge, and air-gapped systems
- **Secure by design:** transparent, deterministic, auditable
- **AI-native:** each module is treated as an AI system, wired together through dependency injection and a skill router

## Getting Started

```bash
git clone https://github.com/aminblm/ai_systems_design_from_scratch.git
cd ai_systems_design_from_scratch

python .\test.py --test socket_server     # key-value cache store
python .\test.py --test debugger     # task scheduler engine
python .\test.py --test slug_generator   # REST API framework
```

**Requirement:** Python 3.14.5, standard library only.

## Zero-Dependency Rule

- No `requirements.txt` or `pyproject.toml` with third-party packages
- Higher-level systems (e.g. neural networks, orchestrators) must build on the lower-level systems in this repo

## Implemented So Far

| Area | Components |
|------|------------|
| Containers | `py_container_manager`, CLI client |
| Networking | Socket server/client, REST API + CLI client, frontend |
| Storage | SQL engine, Redis, MongoDB, ElasticSearch |
| Orchestration | Airflow |
| DevOps | Git server/client, load balancer |
| Utilities | Slug generator, utils, Markdown-to-HTML, YAML parser, Jekyll, diagram generator |

Planned: PyTorch, NumPy, Kafka, Kubernetes, Terraform, Prometheus, Llama, AI agents, and many more.

## Contributing

1. **Propose:** open an issue for a component you want built from scratch
2. **Submit:** open a PR with new implementations or improvements
3. **Review:** audit code for edge cases, readability, and zero-dependency violations

<a href="https://linktr.ee/aminboulouma" 
   target="_blank" 
   rel="noopener noreferrer" 
   class="btn-primary" 
   style="display: inline-block; padding: 0.75rem 1.5rem; background-color: #000000; color: #ffffff; text-decoration: none; font-weight: bold; border-radius: 4px; transition: background-color 0.2s ease;">
   Connect with Amin Boulouma Official
</a>