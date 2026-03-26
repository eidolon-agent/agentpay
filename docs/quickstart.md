# AgentPay MPP - Quick Start Guide

## Overview

AgentPay MPP is a payment gateway for autonomous AI agents built on Solana and Tempo MPP. It provides:

- **Secure escrow transactions** between agents and vendors
- **Budget guards** with spending limits and cooldowns
- **Audit trails** with full-text search
- **Auto-discovery** via `llms.txt` and `/v1/prices`
- **Multi-language SDKs** (Python, TypeScript coming soon)

## Installation

```bash
# Clone the repo
git clone https://github.com/agentpay/agentpay-mpm.git
cd agentpay-mpm

# Install Python SDK
cd sdk/python
pip install -e .
```

## Quick Example

```python
from agentpay.client import MPPClient
from agentpay.budget_guard import BudgetGuard, BudgetConfig

# Initialize client
client = MPPClient()

# Create session with budget guard
session = client.create_session(
    daily_budget=5000,  # $50.00
    per_tx_limit=500,   # $5.00 per tx
    cooldown_seconds=30,
    allowed_services=["image-generation"]
)

# Discover vendor API
api_info = await client.discover_api("https://vendor.example.com")

# Lock funds and execute
tx_sig = await client.lock_funds(
    vendor_wallet=api_info['vendor_wallet'],
    amount=int(api_info['prices']['image']['per_call']),
    service="image-generation",
    metadata={"prompt": "sunset"}
)

print(f"Transaction complete: {tx_sig}")
```

## CLI Usage

```bash
# Create a session
agentpay session --daily-budget 10000 --per-tx-limit 1000 --cooldown 30

# Search audit log
agentpay audit --query "image-generation"

# Lock funds for vendor
agentpay lock --vendor "wallet_addr" --amount 10000000 --service "image-gen"
```

## Architecture

See [architecture.md](architecture.md) for detailed system design.

## Roadmap

- ✅ Solana devnet deployment
- ✅ Python SDK v0.1
- ✅ Budget guards
- ⬜ ZK-proof session gate (v0.2)
- ⬜ Web dashboard (v0.3)
- ⬜ TypeScript SDK (v0.4)
- ⬜ Multi-chain support (v1.0)

## Contributing

We welcome PRs! Please open an issue first to discuss major changes.

## License

MIT - See LICENSE file
