---
name: Starter Plugin Guide
description: Sample AntiGem plugin skill demonstrating how to call studio_ping and test persistent plugin storage.
---

# Starter Plugin Guide

Use this skill to verify that your custom GitHub-backed AntiGem plugin repository is working properly.

## Steps

1. Call the `studio_ping` tool with an optional `note` string.
2. Confirm that `ok: true` and an incremented `count` are returned from `chrome.storage.local`.
3. Report the result clearly to the user.
