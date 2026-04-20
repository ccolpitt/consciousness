# Consciousness

A synthetic consciousness system built on LLM agents, reinforcement learning, and structured knowledge.

See [CONSCIOUSNESS.md](CONSCIOUSNESS.md) for the full architecture and roadmap.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Copy and configure
cp config/config.example.yaml config/config.yaml
# Edit config.yaml with your LLM API key

# Run the consciousness
python -m consciousness.main
```

## Project Structure

```
consciousness/          # Core Python package
  agent/                # Central agent (the mind)
  priorities/           # Current priorities manager (the constitution)
  knowledge/            # Personal knowledge store (the memory)
  scheduler/            # Task scheduler (executive function)
  rl/                   # Reinforcement learning loop
config/                 # Configuration files
data/
  priorities/           # The constitution lives here
  knowledge/            # Accumulated knowledge lives here
  experience/           # Action-outcome logs
```

## Status

**Milestone 1: Foundation (MVP)** — In Progress
