# Memory Layer for Invoice Automation

## Overview

This project implements a lightweight memory-driven learning layer for invoice automation that sits on top of extraction.

## Design

- `MemoryStore` stores Vendor, Correction, and Resolution memories with confidence and reinforcement.
- Pipeline modules: `recall` (fetch memories), `apply` (apply memories to normalize fields), `decide` (heuristics to auto-accept/suggest/escalate), `learn` (store human corrections).
- Utilities: confidence decay/combine, audit trail, duplicate detection.

## Running the demo

Run the demo script (Python 3.9+):

```bash
python3 demo/run_demo.py
```

Outputs are written to `demo/outputs/INV-*.json` showing the required JSON contract fields.

## Notes

- This implementation is heuristic-based and in-memory for demo purposes. It is structured so the MemoryStore can be replaced with a persistent DB.
- Video demo link: PLACEHOLDER_FOR_VIDEO_LINK (attach the recorded demo URL when submitting).
