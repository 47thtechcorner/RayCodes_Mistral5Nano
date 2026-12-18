<div align="center">
  <a href="https://youtu.be/OKB9WRboKIc">
    <img src="https://img.youtube.com/vi/OKB9WRboKIc/0.jpg" alt="Mistral 5 Nano Dropped: 95B AI on 4GB VRAM?! Extreme 1-Bit Test">
  </a>
  <h3>📺 <a href="https://youtu.be/OKB9WRboKIc">Watch the full tutorial on YouTube</a></h3>
</div>

# Mistral 5 Nano (NemoChonk 95B-A7B) Local AI Pipeline

![License](https://img.shields.io/badge/License-Mistral_5_Open_Weight-FF6B00?style=flat-square)
![Model Size](https://img.shields.io/badge/Parameters-95.2B_Total_/_6.7B_Active-FFD400?style=flat-square)
![Cyber Index](https://img.shields.io/badge/Defensive_Cyber_Index-64.4-00D4AA?style=flat-square)
![Local IQ1_S](https://img.shields.io/badge/IQ1__S_GGUF-23.51_GB-3B82F6?style=flat-square)

> **Mistral 5 Nano (NemoChonk 95B-A7B)** is a 512-expert Mixture-of-Experts model built with the NVIDIA Nemotron Coalition that activates only 6.7B parameters per token and supports a 1M-token context window. This repository provides a clean Windows PowerShell setup for extreme 1-bit `IQ1_S` CPU + memory-mapped inference alongside three real-world test workflows.

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| :--- | :--- | :--- | :--- |
| **Research Framework Comparer** | Reads long docs to spot key differences | Two open-source AI research guides | Clean comparison report and spreadsheet |
| **Code Safety Checker** | Finds security weak spots in Python code | Real web login security module | Plain risk report and severity chart |
| **Dashboard Screen Rebuilder** | Turns a screen picture into working web code | Modern store admin dashboard screenshot | Ready-to-open interactive web page replica |

## ⚡ Quick Start (Windows PowerShell)

### Step 1: Setup Environment, Download Weights & Start Local Server

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install requests matplotlib psutil huggingface_hub

hf download AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF `
  NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S/NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S.gguf `
  --local-dir models/nemochonk

git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
git fetch origin refs/pull/35028/head
git checkout 56489a569ded577e5420cedb839c47f0b338a17a
cmake -S . -B build -DGGML_CUDA=OFF -DLLAMA_BUILD_UI=OFF
cmake --build build --target llama-server -j 6

.\build\bin\Release\llama-server.exe `
  -m ..\models\nemochonk\NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S\NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S.gguf `
  -ngl 0 -c 512 -np 1 -t 6 -b 32 -ub 16 --jinja
```

### Step 2: Run Production Pipeline

```powershell
python main.py
```

## 🎯 Practical Use Cases

- 🛡️ **Defensive Code Auditing**: Scan Python authentication and API modules for CWE-mapped risks offline.
- 📊 **Competitive Intelligence**: Condense multi-project technical documentation into structured Markdown and CSV matrices.
- 🎨 **Rapid UI Prototyping**: Convert dashboard screenshots into self-contained HTML and CSS starting points.
- ⚡ **Tunable Reasoning Depth**: Switch between Low, High, and Max reasoning effort depending on latency vs. accuracy needs.
- 🔍 **Hybrid Local Workflows**: Pair Python file tools with local inference for deterministic data extraction.

## 🗺️ Future Feature Roadmap

- 🚀 **Multimodal `mmproj` Auto-Detection**: Streamlined dual-file vision projector flags for native image-to-code runs.
- 🧠 **Chunked 1M-Context Retrieval**: Automated document chunking and citation indexing for large repository bundles.
- 📈 **Live Telemetry Dashboard**: Real-time RAM, pagefile, and token-per-second tracking across quantization tiers.
- 🔌 **Drop-In Small-Model Fallback**: Seamless switching between `IQ1_S` NemoChonk and fast 3B local models.

---

<sub>Keywords: mistral 5 nano, mistral 5 flash, mistral 5 nemochonk, nemochonk nano, mistral 5 gguf, mistral 5 local, mistral 5 1bit, mistral vs deepseek, mistral vs qwen, mistral vs glm, qwen4 35b a3b, qwen3.8 flash next, local ai coding, open weight llm, mistral 5 basalt, mistral 5 nano strata, mistral 5 vision, mistral 5 moe</sub>

