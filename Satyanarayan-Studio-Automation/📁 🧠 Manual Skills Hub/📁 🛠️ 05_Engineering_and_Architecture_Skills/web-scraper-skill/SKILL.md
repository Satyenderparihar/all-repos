---
name: web-scraper-skill
description: "Multi-strategy intelligent web extraction workflow: structured API/JSON-LD discovery first, lightweight HTTP/HTML parsing, headless browser/stealth automation via browser_mcp/dev-browser, and schema-validated output."
---

# Web Scraper Skill (`#48`)

Resilient, ethical, multi-tier data extraction workflow that chooses the lightest reliable strategy before escalating to browser automation.

## When to Activate
- Extracting structured datasets, tables, pricing, product catalogs, documentation, or social feeds from websites cleanly.

## 4-Tier Escalation Ladder (Lightest -> Heaviest)
1. **Tier 1 — Native Feeds & Underlying APIs (Fastest, Zero Rendering Overhead)**:
   - Check RSS/Atom, `sitemap.xml`, OpenGraph/JSON-LD `<script type="application/ld+json">`, `.json` endpoints, or GraphQL/REST XHR calls (`browser_read_network`).
2. **Tier 2 — Direct HTTP + Clean HTML Parsing**:
   - Fetch static/SSR pages cleanly via Python (`requests`/`httpx` + `BeautifulSoup`/`lxml`), respecting rate limits, retries with exponential backoff, and clean headers.
3. **Tier 3 — Stateful Browser Automation (`dev-browser` / `browser_mcp`)**:
   - For SPAs, infinite scroll, login-gated dashboards, or complex pagination, drive DOM/network inspection cleanly (`dev-browser` or `browser_mcp`).
   - Hard boundary: NEVER attempt to solve, bypass, or automate CAPTCHAs/anti-bot challenges; pause and inform the user if gated.
4. **Tier 4 — Normalization, Deduplication & Validation**:
   - Export strict typed schemas (`JSONL` / `CSV` / `SQLite`) with source URL, scrape timestamp, null-rate checks, and idempotent resume keys.
   - Integrate social targets seamlessly with studio `scrapecreators-api` and `agent-reach`.
