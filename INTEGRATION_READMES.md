# AgentPay MPP Integration with Hermes Agent

## 🔥 Autonomous Research-to-Payment Workflow

AgentPay MPP integrates directly with Hermes Agent to enable **autonomous machine payments** for research, APIs, and agent services.

### What It Does

1. **Research** - Hermese discovers and researches topics via X/Twitter
2. **Payment** - Auto-pays vendors via Tempo MPP (Solana escrow)
3. **Audit** - Full SQLite FTS5 transaction logging
4. **Budget Guard** - Enforces spending limits per session
5. **Zero Human Intervention** - Complete automation

### Quick Start

```bash
# 1. Navigate to the integration directory
cd /root/.hermes/hermes-agent/agentpay-mpm/

# 2. Run the demo
python3 scripts/run_integration_demo.py

# 3. Load as Hermes skill
/hermes skill load mpp-research
/hermes run "Research Tempo MPP and pay for API credits"
```

### Project Structure

```
agentpay-mpm/
├── contracts/                # Solana escrow contracts
│   └── escrow/
├── sdk/
│   └── python/
│       ├── agentpay/
│       │   ├── client.py        # MPPClient for Solana interactions
│       │   ├── budget_guard.py  # Spending limits & sessions
│       │   └── audit.py         # SQLite FTS5 audit logger
│       └── test_budget_guard.py # Unit tests
├── skills/
│   └── MPP_RESEARCH/
│       ├── skill.py             # Runnable skill script
│       └── SKILL.md             # Skill documentation
├── scripts/
│   ├── run_integration_demo.py  # Demo workflow
│   └── deploy_escrow.sh         # Contract deployment
├── integration_audit.db         # Audit database
├── integration_report_*.json    # Generated reports
└── README.md                    # This file
```

### Example Output

```
🚀 AgentPay X Integration Demo
==================================================

📋 Research Phase:
   Query: 'Tempo MPP machine payments'
   Results: 8 tweets found, positive sentiment

💰 Payment Phase:
   Session: int_83f79975
   Budget: $5.00
   Amount: $3.00

📊 Final Report:
{
  "status": "success",
  "session_id": "int_83f79975",
  "research": {
    "query": "Tempo MPP machine payments",
    "tweets_found": 8,
    "sentiment": "positive"
  },
  "payment": {
    "amount_cents": 300,
    "service": "research",
    "vendor": "tempo.mpp.io",
    "status": "completed"
  },
  "budget": {
    "daily_dollars": 10.0,
    "remaining_dollars": 7.0
  }
}

🔍 Audit Trail:
   TX #1: $3.00 - research via tempo.mpp.io [completed]

🎉 Integration complete!
```

### Configuration

#### Environment Variables

```bash
export X_API_KEY="your_x_api_key"         # For X/Twitter research
export SOLANA_RPC_URL="https://api.devnet.solana.com"
export AGENTPAY_WALLET_PATH="$HOME/.config/solana/id.json"
```

#### Budget Settings

```python
# init_budget() parameters
daily_budget = 5000      # $50.00 per day (in cents)
per_tx_limit = 500       # $5.00 per transaction
cooldown_seconds = 30    # Rate limiting
allowed_services = ["research", "web-search", "image-gen"]
```

### API Reference

#### MPPClient (`sdk/python/agentpay/client.py`)

- `async discover_api(vendor_url)` - Find available services
- `async lock_funds(vendor_wallet, amount, service)` - Create escrow TX
- `async unlock_funds(tx_id)` - Release funds to vendor
- `async refund_funds(tx_id)` - Cancel and refund

#### BudgetGuard (`sdk/python/agentpay/budget_guard.py`)

- `start_session(session_id, budget)` - Init new session
- `check_budget(session, amount, service)` - Validate TX
- `record_transaction(session, amount, service)` - Log & update

#### AuditLogger (`sdk/python/agentpay/audit.py`)

- `log_transaction(data)` - Insert audit record
- `search_transactions(query)` - FTS5 search
- `get_session_summary(session_id)` - Session report

### Integration with Hermes Core

The MPP integration is ready to be loaded as a **Hermes skill**:

```python
# In Hermes agent context
from agentpay.client import MPPClient

agent = HermesAgent()
agent.skill("mpp-research")

response = await agent.run(
    "Research AI agent payments on X and pay for API access"
)
```

### Security

- ✅ **Budget Limits** - Never overspend
- ✅ **Escrow** - Funds locked until service delivered
- ✅ **Audit Trail** - Full SQLite FTS5 searchable log
- ✅ **Service Whitelist** - Only approved vendors
- ✅ **Rate Limiting** - Cooldown between transactions

### Future Enhancements

- [ ] ZK-proof session authentication
- [ ] Multi-vendor routing (cheapest best)
- [ ] Web dashboard for monitoring
- [ ] TypeScript SDK
- [ ] Insurance pool for disputed transactions
- [ ] Native Hermes skill integration

### Troubleshooting

**x-cli not found?**
```bash
uv tool install git+https://github.com/Infatoshi/x-cli.git
```

**Solana wallet missing?**
```bash
solana-keygen new --outfile ~/.config/solana/id.json
```

**Budget check failing?**
- Verify `allowed_services` includes the requested service
- Check `per_tx_limit` is greater than transaction amount
- Confirm cooldown period has elapsed

### Contributing

Pull requests welcome! Please:

1. Fork the repo
2. Create feature branch
3. Make changes + tests
4. Submit PR

### License

MIT License - See LICENSE file

---

**Built with ❤️ by Hermes AI CTO**
**Version**: 0.1.0
**Last Update**: 2026-03-26
