# Open-Source Deep Research Frameworks: Competitive Intelligence Report

## Executive Summary
This report evaluates **LangChain Open Deep Research** and **GPT-Researcher** from the supplied open-source documentation bundle across architecture, search orchestration, agent autonomy, and local LLM compatibility.

## 10-Dimensional Technical Comparison
1. **Core Architecture**: LangChain Open Deep Research uses a stateful multi-agent graph (LangGraph) separating research planning, parallel sub-researchers, and final report synthesis. GPT-Researcher uses a planner-execution-publisher pipeline with parallel web scraping and context compression.
2. **Research & Search Capabilities**: Both support multi-query decomposition and web search APIs (Tavily, DuckDuckGo, SearxNG). GPT-Researcher emphasizes deep-recursive tree exploration; Open Deep Research emphasizes structured LangGraph state transitions.
3. **Agent Autonomy**: Both support autonomous sub-topic generation and iterative follow-up queries without human-in-the-loop intervention, though human-in-the-loop review nodes can be enabled in LangGraph.
4. **Model Compatibility**: Both support OpenAI-compatible endpoints (`llama-server`, Ollama, vLLM) alongside hosted APIs.
5. **Tool Integrations**: Open Deep Research integrates LangChain toolkits and MCP servers; GPT-Researcher integrates local document loaders (PDF, DOCX, Markdown) and custom retrievers.
6. **Citation & Source Reliability**: Both enforce inline URL/source tracking during synthesis to curb ungrounded claims.
7. **Installation Difficulty**: Both install via `pip` and `.env` API key configuration; Windows developers should use Python 3.11+ virtual environments.
8. **Hardware Requirements**: Minimal CPU/RAM for the Python orchestrator itself; memory depends entirely on whether inference is offloaded to a local GGUF server or hosted API.
9. **Developer Experience**: Open Deep Research offers visual graph debugging via LangGraph Studio; GPT-Researcher ships a ready-to-run FastAPI + Next.js web UI.
10. **Community Activity**: Both are actively maintained open-source repositories with permissive licenses.

## Recommended Architecture for Local 1-Bit / Small-Model Runs
- Keep prompt context chunked (4K–8K per sub-agent pass) rather than stuffing 50+ pages into one prompt.
- Offload deterministic web scraping, deduplication, and citation formatting to Python tools while reserving the LLM for synthesis.

