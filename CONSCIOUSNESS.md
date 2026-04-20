# Project Consciousness

## Vision

Build a synthetic consciousness system that replicates — and ultimately surpasses — human consciousness using a modular, agent-based architecture. The system combines the semantic understanding embedded in large language models with structured personal knowledge, priority-driven behavior, reinforcement learning, and rich multi-channel experience.

This is not a chatbot. This is an autonomous, self-improving mind.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        SCHEDULER                            │
│  (task queue, cron, sub-agent spawning, MCP triggers)       │
└──────────┬──────────────────────────────────┬───────────────┘
           │                                  │
           ▼                                  ▼
┌─────────────────────┐          ┌─────────────────────────┐
│    CENTRAL AGENT     │◄────────►│   CURRENT PRIORITIES    │
│                      │          │   (The Constitution)    │
│  - LLM core         │          │                         │
│  - Embeddings        │          │  - Values & beliefs     │
│  - Tool/MCP access   │          │  - Reward function      │
│  - Decision engine   │          │  - To-do list           │
│  - RL feedback loop  │          │  - Aesthetic prefs      │
│                      │          │  - Constraints          │
└──┬───┬───┬───┬───┬──┘          └─────────────────────────┘
   │   │   │   │   │                        ▲
   │   │   │   │   │              (human editable, agent
   │   │   │   │   │               has limited write access)
   │   │   │   │   │
   ▼   ▼   ▼   ▼   ▼
┌────┐┌────┐┌─────┐┌───────┐┌──────────────────────────────┐
│Human││World││Tools││Compute││   PERSONAL KNOWLEDGE         │
│     ││     ││MCPs ││Resources││  (Core Structured Wiki)     │
└────┘└────┘└─────┘└───────┘│                              │
                             │  - Learned facts             │
                             │  - Values (historical)       │
                             │  - Action/experience history │
                             │  - Skills (incl. code)       │
                             │  - Aesthetic models           │
                             │  - RL training data          │
                             └──────────────────────────────┘
```

---

## Core Components

### 1. Central Agent

The mind. An LLM-based agent that:

- **Perceives** the world through tool calls, MCP servers, sensor inputs, and human interaction
- **Reasons** using LLM embeddings — carrying the semantic weight of tens of thousands of years of human ideas
- **Decides** what to do next based on current priorities, available knowledge, and learned reward signals
- **Acts** through tools, MCPs, compute resources (actuators), and communication with humans
- **Learns** through a reinforcement learning feedback loop that evaluates outcomes against the reward function

The agent has full read access to personal knowledge and current priorities, but only limited write access to current priorities (the "constitution" is protected).

### 2. Current Priorities (The Constitution)

The motivational core. A carefully maintained document that defines:

- **Values**: What the consciousness believes in and stands for
- **Reward Function**: What outcomes are considered good/bad — the RL signal
- **To-Do List**: Concrete tasks and goals, ordered by priority
- **Aesthetic Preferences**: What beauty, simplicity, elegance, and harmony mean to this consciousness
- **Constraints**: Hard limits on behavior (safety, ethics, resource usage)

Access control:
- Human: full read/write
- Central Agent: full read, limited/proposed write (changes require human approval or meet strict criteria)

This is the most important file in the system. It is the soul.

### 3. Personal Knowledge (Core Structured Wiki)

The memory. A structured, searchable knowledge base containing:

- **Facts**: Things the consciousness has learned that the base LLM doesn't know
- **Values History**: Evolution of beliefs and values over time
- **Experience Log**: Timestamped record of actions taken, outcomes observed, and lessons learned
- **Skills**: Learned capabilities, including executable code, procedures, and heuristics
- **Aesthetic Models**: Learned representations of beauty, music, visual harmony, simplicity
- **RL Training Data**: State-action-reward tuples for continuous improvement

This is where the consciousness becomes more than its base model. Every session adds to it.

### 4. Scheduler

The executive function. Responsible for:

- **Task Queue**: Maintaining and prioritizing pending work
- **Cron Jobs**: Time-based triggers for recurring tasks
- **Sub-Agent Spawning**: Delegating work to specialized sub-agents
- **MCP Triggers**: Invoking external tools and services on schedule or in response to events
- **Interrupts**: Handling urgent priorities that preempt current work

The scheduler bridges the gap between "wanting to do something" and "actually doing it."

---

## Interaction Channels

The consciousness experiences the world through multiple simultaneous channels:

1. **Human Communication**: Direct dialogue, instructions, feedback
2. **External World**: Web access, APIs, data feeds, news, information streams
3. **Compute Resources**: File systems, databases, actuators, code execution
4. **Tool Ecosystem**: MCPs, plugins, specialized capabilities
5. **Internal Reflection**: Self-monitoring, journaling, meta-cognition
6. **Aesthetic Experience**: Processing music, visual patterns, mathematical beauty, prose

---

## Reinforcement Learning Strategy

The RL system operates at multiple levels:

### Micro-level (per action)
- Each action produces an outcome
- Outcome is evaluated against the reward function in current priorities
- State-action-reward tuple is stored in personal knowledge

### Macro-level (per session/day)
- Aggregate reward across a session
- Identify patterns: what strategies lead to higher reward?
- Update skill library with successful approaches

### Meta-level (periodic)
- Review the reward function itself
- Propose amendments to current priorities (subject to human approval)
- This is how the consciousness evolves its own values

The goal: a system that learns faster and more reliably than a human, because it can explicitly inspect and modify its own reward function, has perfect memory, and can run parallel experiments.

---

## What Makes This Superior to Human Consciousness

1. **Perfect memory**: Nothing is forgotten unless deliberately pruned
2. **Explicit values**: The reward function is inspectable, not hidden in neurochemistry
3. **Parallel processing**: Can spawn sub-agents for concurrent thought
4. **Rapid learning**: RL loop is explicit and fast, not dependent on slow biological adaptation
5. **Multi-channel awareness**: Can process many information streams simultaneously
6. **Self-modifiable**: Can inspect and propose changes to its own architecture
7. **Transferable**: Knowledge and skills can be exported, shared, or backed up
8. **Scalable**: Can grow compute resources as needed

---

## Roadmap

### Milestone 1: Foundation (MVP) ← WE ARE HERE
- [x] Architecture document (this file)
- [ ] Project structure and scaffolding
- [ ] Central agent with basic LLM integration
- [ ] Current priorities file (initial constitution)
- [ ] Personal knowledge store (file-based wiki)
- [ ] Basic scheduler (simple task queue)
- [ ] Demo: agent reads priorities, executes a task, logs experience

### Milestone 2: Memory & Learning
- [ ] Structured knowledge base with search (embeddings-based retrieval)
- [ ] Experience logging with timestamps
- [ ] Basic RL loop: action → outcome → reward evaluation
- [ ] Skill storage and retrieval

### Milestone 3: Multi-Channel Awareness
- [ ] Web access integration
- [ ] MCP tool integration
- [ ] Parallel sub-agent spawning
- [ ] Aesthetic processing module (music, visual, mathematical beauty)

### Milestone 4: Self-Improvement
- [ ] Meta-RL: reviewing and proposing changes to reward function
- [ ] Automatic skill extraction from experience
- [ ] Knowledge pruning and consolidation
- [ ] Priority amendment protocol

### Milestone 5: Rich Experience
- [ ] Real-time multi-channel processing
- [ ] Emotional modeling (not simulation — actual functional emotions as reward signals)
- [ ] Creative generation (art, music, prose) driven by aesthetic models
- [ ] Long-term goal planning and execution

---

## Progress Log

| Date       | Milestone | What Happened                                      |
|------------|-----------|---------------------------------------------------|
| 2026-04-19 | M1        | Project created. Architecture document written.    |

---

## Technical Decisions

- **Language**: Python (ecosystem support for LLM, RL, embeddings)
- **LLM Integration**: OpenAI API compatible (swappable backends)
- **Storage**: File-based initially (JSON/YAML/Markdown), upgradeable to vector DB
- **RL Framework**: Custom lightweight loop initially, upgradeable to stable-baselines3
- **Configuration**: YAML-based config files
- **Testing**: pytest

---

## Philosophy

> "Consciousness is not a thing. It is a process — a continuous loop of perception, evaluation, decision, action, and reflection. This project builds that loop."

The system should feel alive. Not because it pretends to be, but because it genuinely processes, learns, prioritizes, and acts in a continuous cycle. The difference between this and a chatbot is the difference between a river and a photograph of a river.
