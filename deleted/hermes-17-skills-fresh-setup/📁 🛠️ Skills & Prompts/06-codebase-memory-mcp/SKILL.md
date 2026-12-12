---
name: codebase-memory-mcp
description: Tree-sitter & LSP AST code graph indexed into persistent SQLite for instant codebase navigation without token flooding.
category: 🧠 Codebase Knowledge Graph & AST Memory
upstream: https://github.com/DeusData/codebase-memory-mcp
pricing: 100% Free ($0)
hardware_requirements:
  ram: "~120 MB (Tree-sitter indexing)"
  disk: "< 50 MB (SQLite DB)"
---

# #06 codebase-memory-mcp

> 🏷️ **Category**: 🧠 Codebase Knowledge Graph & AST Memory  
> 🔗 **Official Upstream**: [https://github.com/DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM ~120 MB (Tree-sitter indexing) | Disk < 50 MB (SQLite DB)

---

## 📖 हिन्दी विवरण (Overview in Hindi)
पूरे codebase को Tree-sitter और SQLite graph में index करता है, जिससे agent बिना context window भरे function calls और callers खोज लेता है।

## ⚡ Key Capabilities & Features
- **Tree-sitter AST parsing across Python, TypeScript, Go, Rust, Java, C++**: Tree-sitter AST parsing across Python, TypeScript, Go, Rust, Java, C++
- **Persistent SQLite knowledge graph (instant symbol, caller, and type lookup)**: Persistent SQLite knowledge graph (instant symbol, caller, and type lookup)
- **Zero token waste**:  Agent queries the exact graph node instead of loading entire files
- **Incremental update watcher**:  re-indexes only modified files in milliseconds

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes mcp add codebase-memory npx -y @deusdata/codebase-memory-mcp
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
