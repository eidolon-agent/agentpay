---
name: mpp-research
description: Autonomous MPP payment for research APIs using Tempo machine payments
version: 0.1.0
author: AI CTO
license: MIT
platforms: [linux]
prerequisites:
  commands: [x-cli, python3]
  env_vars: [X_API_KEY, X_API_SECRET, X_BEARER_TOKEN, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET, SOLANA_RPC_URL]
metadata:
  hermes:
    tags: [research, payment, mpp, tempo, autonomous]
    homepage: https://github.com/agentpay/agentpay-mpm
---

# MPP Research Skill

Autonomous agent that researches topics on X and pays for API calls via Tempo MPP.

## What It Does

1. **Research** - Search X/Twitter for trending topics
2. **Payment** - Lock funds in Solana escrow via MPP
3. **Audit** - Full transaction logging with budget guard
4. **Automation** - Complete workflow without human intervention

## Setup

### 1. Install Dependencies

```bash
# Solana tools (optional for advanced use)
curl -sSfL https://release.solana.com/v1.17.0/install | sh

# Python SDK
cd /root/.hermes/hermes-agent/agentpay-mpm/sdk/python
pip3 install -e .
```

### 2. Configure Credentials

```bash
# X/Twitter API (required)
export X_API_KEY="your_key"
export X_API_SECRET="your_secret"
export X_BEARER_TOKEN="your_bearer"
export X_ACCESS_TOKEN="your_access_token"
export X_ACCESS_TOKEN_SECRET="your_access_token_secret"

# Solana (optional - defaults to devnet)
export SOLANA_RPC_URL="https://api.devnet.solana.com"

# AgentPay wallet (optional)
export AGENTPAY_WALLET_PATH="$HOME/.config/solana/id.json"
```

## Usage

### Simple Research-Pay Workflow

```python
from skills.mpp_research import MPPResearchAgent

agent = MPPResearchAgent()
agent.init_budget(daily_budget=5000, per_tx_limit=500)

result = await agent.autonomous_workflow(
    research_query="AI agent payments",
    vendor_url="https://your-api.com",
    service="research",
    payload={"action": "analyze_trends"},
    max_budget=200
)

print(result)
# {
#   "status": "success",
#   "research_count": 15,
#   "tx_signature": "5f3k...9a2b",
#   "amount_paid": 200
# }
```

### CLI Usage

```bash
# Direct execution
python agentpay-mpm/skills/MPP_RESEARCH/skill.py \
  --query "Tempo MPP integration" \
  --vendor "https://demo-api.mpp.io" \
  --service "research" \
  --budget 300

# Through Hermes CLI
/hermes mpp-research "AI payments trends" --vendor https://api.example.com
```

## Features

- ✅ **Budget Guard** - Never overspend your session
- ✅ **Audit Trail** - Full SQLite FTS5 searchable logs
- ✅ **Auto-Discovery** - llms.txt API detection
- ✅ **Escrow Security** - Solana-based transaction locking
- ✅ **Cooldown** - Rate limiting between API calls

## Example Output

```
🚀 Starting autonomous workflow: AI agent payments
✅ Research complete: 12 tweets found
🔎 Discovering: https://demo-api.mpp.io
🔍 API services found: ['pricing', 'research', 'analytics']
💰 Locking $3.00 for research
✅ Transaction sent: 4xK8...mN2p
📊 Result: {
  "status": "success",
  "research_tweets": 12,
  "total_spent": 300,
  "remaining_budget": 1700
}
```

## Integration with Hermes Core

This skill can be loaded via Hermes agent:

```bash
/hermes skill load mpp-research
/hermes run "Research AI agent payments and pay for API credits"
```

## Troubleshooting

**x-cli not found?**
```bash
uv tool install git+https://github.com/Infatoshi/x-cli.git
```

**Solana wallet missing?**
```bash
solana-keygen new --outfile ~/.config/solana/id.json
```

**Budget check failing?**
- Check daily_budget and per_tx_limit
- Verify cooldown_seconds hasn't elapsed
- Ensure service is in allowed_services list

## Security Notes

⚠️ **Never commit credentials** to public repos
⚠️ **Use devnet** for testing before mainnet
⚠️ **Set small budgets** until you trust the workflow
⚠️ **Review audit logs** regularly

## Roadmap

- [ ] ZK-proof session authentication
- [ ] Multi-vendor routing
- [ ] Web dashboard for monitoring
- [ ] TypeScript SDK
- [ ] Insurance pool for disputed transactions

---

**Last Updated**: 2026-03-26  
**Version**: 0.1.0
