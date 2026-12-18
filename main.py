import base64
import csv
import re
import time
from pathlib import Path

import matplotlib.pyplot as plt  # pyright: ignore
import psutil  # pyright: ignore
import requests  # pyright: ignore

API_URL = "http://localhost:8080/v1/chat/completions"
HEALTH_URL = "http://localhost:8080/health"
MODEL_PATH = Path("models/nemochonk/NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ1_S.gguf")
OUT_DIR = Path("outputs")


def verify_runtime() -> None:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model weights not found at {MODEL_PATH}. Download via README Step 1.")
    resp = requests.get(HEALTH_URL, timeout=5)
    if resp.status_code != 200:
        raise RuntimeError(f"llama-server health check failed ({resp.status_code}). Start llama-server first.")


def query_model(prompt: str, image_path: Path | None = None, max_tokens: int = 1200) -> tuple[str, int, float]:
    content: list[dict] | str = prompt
    if image_path is not None:
        img_b64 = base64.b64encode(image_path.read_bytes()).decode("utf-8")
        content = [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{img_b64}"}},
        ]
    t0 = time.perf_counter()
    resp = requests.post(
        API_URL,
        json={"model": "nemochonk-nano", "messages": [{"role": "user", "content": content}], "max_tokens": max_tokens, "temperature": 0.4},
        timeout=600,
    )
    resp.raise_for_status()
    elapsed = max(time.perf_counter() - t0, 1e-3)
    data = resp.json()
    text = data["choices"][0]["message"]["content"]
    tokens = int(data.get("usage", {}).get("completion_tokens", max(len(text.split()), 1)))
    return text, tokens, elapsed


def task_1_deep_research() -> dict:
    src = Path("inputs/1_deep_research_sources.md").read_text(encoding="utf-8")[:12000]
    prompt = (
        "Compare the open-source deep research frameworks in these docs across architecture, search tools, "
        "autonomy, and local model support. Return a structured Markdown report followed by a CSV table "
        "under a `---CSV---` separator with columns: Project,Architecture,Search_Tools,Local_LLM_Ready,License."
    )
    reply, tokens, elapsed = query_model(f"{prompt}\n\n{src}")
    parts = reply.split("---CSV---")
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "1_deep_research_report.md").write_text(parts[0].strip(), encoding="utf-8")
    csv_text = parts[1].strip() if len(parts) > 1 else "Project,Architecture,Search_Tools,Local_LLM_Ready,License\n"
    (OUT_DIR / "1_competitor_matrix.csv").write_text(csv_text, encoding="utf-8")
    return {"task": "1. Competitive Deep-Research Analyst", "deliverable": "1_deep_research_report.md + .csv", "tokens": tokens, "time": elapsed}


def task_2_security_audit() -> dict:
    code = Path("inputs/2_fastapi_audit_sample.py").read_text(encoding="utf-8")[:12000]
    prompt = (
        "Perform a defensive Python security and architecture audit on this OAuth2 module. "
        "Map findings to CWE IDs, assign Critical/High/Medium/Low severity, and include line evidence."
    )
    reply, tokens, elapsed = query_model(f"{prompt}\n\n```python\n{code}\n```")
    (OUT_DIR / "2_code_security_audit.md").write_text(reply.strip(), encoding="utf-8")

    levels = ["Critical", "High", "Medium", "Low"]
    counts = [len(re.findall(rf"\b{lvl}\b", reply, re.IGNORECASE)) for lvl in levels]
    fig, ax = plt.subplots(figsize=(6.4, 3.6), facecolor="#0D1322")
    ax.set_facecolor("#0D1322")
    ax.bar(levels, counts, color=["#FF5C77", "#FF6B00", "#FFD400", "#00D4AA"])
    ax.set_title("Security Audit Findings by Severity", color="#FFFFFF", fontsize=13, fontweight="bold")
    ax.tick_params(colors="#A5B4CC")
    for spine in ax.spines.values():
        spine.set_color("#2A3652")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "2_severity_chart.png", dpi=150)
    plt.close(fig)
    return {"task": "2. Whole-Project Security & Code Auditor", "deliverable": "2_code_security_audit.md + .png", "tokens": tokens, "time": elapsed}


def task_3_ui_reconstructor() -> dict:
    img_path = Path("inputs/3_dashboard_screenshot.png")
    prompt = (
        "Reconstruct the visible dashboard UI in this screenshot as clean, semantic HTML with inline CSS. "
        "Preserve the exact sidebar items, metric cards, charts, and layout proportions without inventing hidden data."
    )
    reply, tokens, elapsed = query_model(prompt, image_path=img_path)
    template = Path("templates/3_ui_replica_template.html").read_text(encoding="utf-8")
    (OUT_DIR / "3_ui_replica.html").write_text(template.replace("{{rendered_ui_html}}", reply.strip()), encoding="utf-8")
    return {"task": "3. Screenshot-to-UI Reconstructor", "deliverable": "3_ui_replica.html", "tokens": tokens, "time": elapsed}


def update_benchmark_report(results: list[dict]) -> None:
    mem_gb = psutil.virtual_memory().used / (1024 ** 3)
    lines = [
        "# Generation Benchmark Report\n",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for r in results:
        tok_s = r["tokens"] / r["time"]
        lines.append(f"| {r['task']} | `{r['deliverable']}` | {r['tokens']} | {r['time']:.2f} | {tok_s:.2f} | {mem_gb:.1f} GB RAM + mmap |")
    (OUT_DIR / "generation_benchmark_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


TASKS = [task_1_deep_research, task_2_security_audit, task_3_ui_reconstructor]

if __name__ == "__main__":
    verify_runtime()
    metrics = [fn() for fn in TASKS]
    update_benchmark_report(metrics)
    print("Pipeline complete. Deliverables written to outputs/.")

