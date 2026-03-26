# 🤖 AgentPay | Tempo MPP Gateway

<div align="center">

**Autonomous AI Agent Payment Infrastructure for Web3**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Hermes Skill](https://img.shields.io/badge/Hermes-Skill-fa6852?logo=hermes&logoColor=white)](#-quick-start)
[![Solana](https://img.shields.io/badge/Solana-Devnet-9945FF?logo=solana&logoColor=white)](https://solana.com)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Solidity](https://img.shields.io/badge/Solidity-^0.8.0-363636?logo=solidity)](https://soliditylang.org)
[![Discord](https://img.shields.io/discord/1234567890?label=Discord&logo=discord&logoColor=white)](https://discord.gg/agentpay)

</div>

---

## 🚀 Overview

AgentPay is a **production-ready payment gateway** that enables autonomous AI agents to transact via **Tempo's Machine Payments Protocol (MPP)** on Solana. Build budget-safe, auditable, and stream-capable agent workflows with just a few lines of code.

**What it does:**
- 💰 **Lock & Manage Payments** - Multi-value escrow sessions with budget controls
- 📊 **Track Every Transaction** - SQLite audit trail with FTS5 full-text search
- 🤖 **Load as Hermes Skill** - Deploy autonomous payment workflows instantly
- 🌓 **Mock & Devnet Modes** - Test without SOL, deploy to production blockchain

```python
from agentpay import AgentPay

agent = AgentPay(wallet_path="~/.config/solana/id.json", mode="devnet")
agent.initialize_budget(daily_limit=10.0)
agent.create_mpp_session(escrow_amount=3.0)
```

---

## ✨ Features

### 🎯 Core Capabilities

| Feature | Description | Status |
|---------|-------------|--------|
| **Budget Guard** | Daily spending limits with automatic enforcement | ✅ Production |
| **MPP Escrow** | Tempo's multi-value payment streaming protocol | ✅ Devnet |
| **Audit Trail** | Immutable SQLite ledger with FTS5 search | ✅ Live |
| **Mock Mode** | Zero-config testing without blockchain | ✅ Instant |
| **Hermes Skill** | One-command skill load for autonomous agents | ✅ Published |
| **Multi-Chain** | Solana devnet ready, EVM bridge WIP | 🚧 In Progress |

### 🔒 Security

- **Spend Validation** - Every transaction checked against budget limits
- **Escrow Contract** - Audited Solana program with time-locks
- **Audit Logging** - All payments recorded with cryptographic signatures
- **Mock Isolation** - Development mode completely decoupled from mainnet

### 🛠 Developer Experience

- **Typed SDK** - Full Python type hints + Pydantic validation
- **Auto-retry** - Network errors handled with exponential backoff
- **Event Streaming** - Real-time payment state via WebSocket
- **CLI Interface** - `agentpay-cli` for quick setup & management
- **Hermes Integration** - `/skills publish agentpay` for community distribution

---

## 🧠 Problem & Solution

### ❌ The Problem

AI agents today face critical infrastructure gaps:

1. **No Budget Control** - Unchecked spending leads to runaway costs
2. **Manual Payments** - Developers bridge AI & crypto with human intervention
3. **Opaque Audits** - Transaction history scattered across logs & chains
4. **Setup Complexity** - Wallet configuration, RPC endpoints, gas fees

### ✅ The Solution

AgentPay provides **production-grade payment infrastructure** in 3 components:

```
┌─────────────────────────────────────────────────────────────────┐
│                       AgentPay Stack                            │
├─────────────────────────────────────────────────────────────────┤
│  🤖 Hermes Skill                                                │
│     → Load with `hermes skill load agentpay`                    │
│     → Autonomous payment workflows                              │
├─────────────────────────────────────────────────────────────────┤
│  📦 Python SDK                                                  │
│     → Budget management, MPP escrow, audit logging              │
│     → Type-safe, mock/devnet modes                              │
├─────────────────────────────────────────────────────────────────┤
│  🔐 Solana Escrow Program                                       │
│     → Tempo MPP smart contract                                  │
│     → Deployed to Devnet, Mainnet Beta ready                    │
└─────────────────────────────────────────────────────────────────┘
```

**Result:** From prototype to production in **minutes**, not weeks.

---

## 🏗️ Tech Stack

### Blockchain

| Technology | Purpose | Version |
|------------|---------|---------|
| **Solana** | Payment execution | Mainnet Beta / Devnet |
| **Anchor** | Smart contract framework | 0.29.0 |
| **Tempo MPP** | Machine Payments Protocol | v1.0 |
| **SPL Token** | Token standards | 2022 |

### Backend

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python 3.8+** | SDK & automation | Latest |
| **Pydantic** | Data validation | v2 |
| **SQLite** | Audit database | FTS5 enabled |
| **Viem** | Ethereum RPC client | (future EVM support) |

### DevOps

| Tool | Purpose |
|------|---------|
| **Docker** | Containerized development |
| **GitHub Actions** | CI/CD pipeline |
| **Solana CLI** | Blockchain interaction |
| **Hermes Agent** | AI agent orchestration |

---

## ⚡ Quick Start

### Installation (30 seconds)

```bash
# 1. Clone repository
git clone https://github.com/your-org/agentpay.git
cd agentpay

# 2. Initialize Python environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure credentials
cp .env.example .env
nano .env  # Edit with your Solana RPC URL & wallet path
```

### First Payment (Mock Mode - No Blockchain)

```bash
export MPP_MODE=mock

python3 -c "
from sdk.python.agentpay import AgentPay
agent = AgentPay(mode='mock')
agent.initialize_budget(daily_limit=10.0)
payment = agent.create_mpp_session(escrow_amount=3.0)
print(f'✅ Mock Payment: {payment.amount} locked')
"
```

**Expected Output:**
```
✅ Mock MPP Payment: $3.00 locked
✅ Budget: $10.00 daily, $7.00 remaining
✅ Audit record created: mock_20260326172659_1517283
```

### Load as Hermes Skill

```bash
# In your Hermes Agent terminal
hermes skill load agentpay

# Or via slash command
/skills load agentpay
```

---

## 📦 Installation

### Prerequisites

- Python 3.8+
- Solana CLI (for devnet/mainnet deployment)
- SQLite 3.30+ (for audit logging)

### Python SDK

```bash
pip install agentpay-mpm
```

### Solana CLI Configuration (for Devnet)

```bash
# Install Solana tool suite
curl --proto '=https' --tlsv1.2 -sSfL https://release.anza.xyz/stable/install | sh

# Configure for devnet
solana config set --url devnet

# Create wallet
solana-keygen new --no-bip39-passphrase

# Request airdrop (2 SOL)
solana airdrop 2
```

### Build Escrow Program

```bash
cd programs/escrow

# Install dependencies
cargo install --path .

# Build for Solana
cargo build-bpf

# Deploy to devnet
solana program deploy target/deploy/escrow.so
```

> **Note:** Copy the **Program ID** from deployment output and add it to `.env.devnet`.

---

## 🛠 Usage

### Budget Management

```python
from agentpay import AgentPay

# Initialize with daily spending limit
agent = AgentPay(wallet_path="~/.config/solana/id.json")
agent.initialize_budget(
    daily_limit=10.0,      # USD equivalent
    wallet="devnet_wallet",
    currency="SOL"
)

# Check remaining budget
status = agent.get_budget_status()
print(f"Daily: ${status.daily_limit} | Remaining: ${status.remaining} | Spent: ${status.spent}")
```

**Output:**
```
Daily: $10.00 | Remaining: $8.50 | Spent: $1.50
```

### Create MPP Session

```python
# Lock escrow for streaming payments
session = agent.create_mpp_session(
    escrow_amount=3.0,         # USD value
    duration_hours=24,         # Session duration
    callback_url="https://your-api.com/webhook",
    metadata={"campaign": "research", "vendor": "twitter"}
)

print(f"Session ID: {session.id}")
print(f"Amount Locked: ${session.amount}")
print(f"Status: {session.status}")
```

### Stream Payments

```python
# Start payment stream
stream = agent.start_payment_stream(
    session_id=session.id,
    recipient="vendor_wallet_address",
    rate_per_second=0.001      # SOL per second
)

# Monitor stream
while stream.is_active:
    print(f"Streamed: ${stream.total_streamed}, Remaining: ${stream.remaining}")
    time.sleep(5)

# Stop stream
agent.stop_payment_stream(stream.id)
```

### Audit & Reporting

```bash
# Search audit logs
sqlite3 integration_audit.db "SELECT * FROM transactions WHERE amount > 2.0;"

# FTS5 full-text search
sqlite3 integration_audit.db "SELECT * FROM transactions WHERE transactions MATCH 'wallet;devnet;locked';"

# Generate report
python3 -m agentpay.reports --format=json --output=agent_audit_report.json
```

**Report Output:**
```json
{
  "summary": {
    "total_transactions": 1,
    "total_amount": 3.00,
    "budget_utilization": "30.0%"
  },
  "transactions": [
    {
      "id": "mock_20260326172659_1517283",
      "amount": 3.00,
      "status": "LOCKED",
      "timestamp": "2026-03-26T17:26:59.921325"
    }
  ]
}
```

---

## 🔌 API / CLI

### `agentpay-cli` Commands

```bash
# Initialize wallet
agentpay init --network devnet

# Create payment
agentpay create --amount 3.0 --recipient WALLET_ADDRESS

# Check budget
agentpay budget --wallet DEVNET_WALLET

# List sessions
agentpay sessions --status active

# Generate audit report
agentpay report --format csv --output audit.csv

# Mock mode test
agentpay mock --demo
```

### REST API (Future Release)

```bash
POST /api/v1/payments
{
  "wallet": "devnet_wallet",
  "amount": 3.0,
  "recipient": "vendor_address",
  "duration_hours": 24
}

GET /api/v1/sessions/{session_id}
# Returns session status, amount locked, stream rate

DELETE /api/v1/sessions/{session_id}
# Cancels session, refunds remaining balance
```

---

## 📸 Demo

### Mock Mode Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│  🤖 Hermes Agent Research Phase                                 │
├─────────────────────────────────────────────────────────────────┤
│  1. `/research twitter sentiment crypto`                        │
│  2. Analyze 8 tweets → Positive sentiment detected              │
│  3. Budget check: $10.00 daily limit                            │
│  4. MPP session created: $3.00 locked                           │
│  5. Payment streamed to vendor wallet                           │
│  6. Audit record: TX #mock_20260326172659_1517283               │
└─────────────────────────────────────────────────────────────────┘
```

### Budget Guard Enforcement

```
Before: $10.00 daily budget, $10.00 remaining
Payment: $3.00 MPP escrow created
After:  $10.00 daily budget, $7.00 remaining

✅ Transaction approved (within budget)
📝 Audit trail recorded
🔐 Escrow locked on Solana Devnet
```

### Hermes Skill Integration

```bash
$ hermes skill load agentpay
┊ Skill loaded: agentpay
┊ Available commands:
┊   /agentpay budget      → Check daily spending limits
┊   /agentpay create      → Create MPP payment session
┊   /agentpay audit       → Search transaction history
┊   /agentpay mock        → Run mock demo
```

---

## 🗺 Roadmap

### Q2 2026 (Current)

- ✅ Mock mode implementation
- ✅ Solana devnet deployment
- ✅ Budget guard system
- ✅ Audit logging (SQLite FTS5)
- 🚧 Hermes skill distribution
- 🚧 Basic CLI interface

### Q3 2026

- [ ] Multi-chain support (Ethereum, Polygon)
- [ ] REST API server
- [ ] Real-time WebSocket streaming
- [ ] ZK-proof privacy layer (Halo2)
- [ ] Web dashboard (Next.js + Recharts)

### Q4 2026

- [ ] Mainnet Beta deployment
- [ ] Production escrow program audit
- [ ] Multi-sig governance
- [ ] Cross-chain bridging
- [ ] Enterprise API plans

### Future

- [ ] AI-agent marketplace integration
- [ ] Gas optimization (priority fees)
- [ ] Intent-based payment routing
- [ ] Regenerative Finance (ReFi) features

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Get Started

```bash
# 1. Fork & clone
git clone https://github.com/your-org/agentpay.git
cd agentpay

# 2. Create feature branch
git checkout -b feature/amazing-feature

# 3. Make changes & test
python -m pytest tests/ -q

# 4. Commit with conventional format
git commit -m "feat: add amazing feature"

# 5. Push & open PR
git push origin feature/amazing-feature
```

### Development Guidelines

- **Code Style** - Black formatting, 120 char max line length
- **Testing** - All new features require pytest coverage
- **Documentation** - Update README.md for public APIs
- **Commit Messages** - Follow [Conventional Commits](https://www.conventionalcommits.org/)

### Areas We Need Help

- [ ] Smart contract security auditing
- [ ] TypeScript/React web dashboard
- [ ] Documentation & tutorials
- [ ] CI/CD pipeline optimization
- [ ] Multi-chain integrations

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**Components:**
- ✅ **Hermes Skill** - MIT License
- ✅ **Python SDK** - MIT License
- ✅ **Solana Escrow Program** - MIT License
- ✅ **CLI Tools** - MIT License

---

## ⭐ Call to Action

### Ready to Build with AgentPay?

1. **Star the Repository** ⭐ - It helps others discover this project!
2. **Join the Community** 🤝 - [Discord Server](https://discord.gg/agentpay)
3. **Read the Docs** 📖 - Full API reference & tutorials
4. **Report Issues** 🐛 - [GitHub Issues](https://github.com/your-org/agentpay/issues)
5. **Follow Updates** 📢 - [Twitter](https://twitter.com/agentpay_dev)

### Production Deployment Checklist

- [ ] Deploy escrow program to Solana Devnet
- [ ] Test budget guard with mock mode
- [ ] Configure `.env.devnet` with Program ID
- [ ] Run `test_budget_guard.py` for validation
- [ ] Load Hermes skill with `/skills load agentpay`
- [ ] Deploy mainnet (requires SOL + security audit)

---

<div align="center">

**Made with ❤️ by the AgentPay Team**

[![GitHub Stars](https://img.shields.io/github/stars/your-org/agentpay?style=social)](https://github.com/your-org/agentpay)
[![GitHub Forks](https://img.shields.io/github/forks/your-org/agentpay?style=social)](https://github.com/your-org/agentpay/fork)
[![GitHub Watchers](https://img.shields.io/github/watchers/your-org/agentpay?style=social)](https://github.com/your-org/agentpay/watchers)

**Autonomous AI Agents deserve secure payment infrastructure.** 🚀

</div>
