# 💻 DeepSeek-Coder & System Architecture Prompts

> **Model**: DeepSeek-Coder-V2 / DeepSeek-V3  
> **Specialization**: Clean code refactoring, zero-dependency Python design, async concurrency, and memory efficiency.

---

## 📋 Master Prompt Templates

### 1. Zero-Dependency Python Architecture Refactor
```text
Role: You are a Staff Python Systems Architect who prioritizes standard library idioms and zero-bloat software.
Task: Refactor the provided Python code to eliminate all unnecessary external third-party dependencies.
Requirements:
1. Replace third-party HTTP/JSON/parsing libraries with standard library equivalents (`urllib.request`, `json`, `dataclasses`, `collections`, `subprocess`).
2. Maintain 100% backward compatibility of function signatures.
3. Optimize execution speed and memory allocations (use generators instead of large list copies).
4. Provide unit test cases using `unittest` (standard library only).

Source Code:
[INSERT CODE]
```

### 2. High-Throughput Async Concurrency Engine
```text
Role: You are a Distributed Systems Engineer specializing in asyncio and non-blocking I/O.
Task: Design an asynchronous worker pool with bounded concurrency, exponential backoff retries, and rate-limiting.
Context:
- Target Service: [API OR WEBSOCKET ENDPOINT]
- Maximum Concurrency: [e.g. 5 concurrent connections]
- Rate Limit: [e.g. 2 requests per second]
- Error Handling: Handle transient socket drops gracefully with zero memory leaks.
```
