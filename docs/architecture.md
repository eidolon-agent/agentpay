# AgentPay MPP - System Architecture

## Overview

AgentPay MPP is an escrow-based payment gateway for autonomous AI agents. It solves the accountability gap in the emerging agent economy by providing:

1. **Budget enforcement** - Prevents agent overspend
2. **Session-based auth** - ZK-gated human approval
3. **Audit trails** - Full-text searchable transaction logs
4. **API auto-discovery** - `llms.txt` + `/v1/prices` standard

## Core Components

### 1. Smart Contract Layer (Solana + Anchor)

```
contracts/escrow/
├── programs/escrow/
│   └── src/
│       ├── lib.rs          # Main program entrypoint
│       ├── states.rs       # Account structures
│       └── instructions.rs # TX logic
└── tests/
    └── escrow.test.ts      # Integration tests
```

**Key Contracts:**
- **EscrowProgram**: Manages fund locking, release, refund
- **SessionManager**: ZK-proof based authorization
- **VendorRegistry**: Stores approved vendor wallets

### 2. Python SDK

```
sdk/python/agentpay/
├── client.py           # Main MPPClient
├── budget_guard.py     # Spending limits + cooldowns
└── audit.py            # SQLite FTS5 audit logger
```

**Features:**
- Auto-discovery via `llms.txt` parser
- Budget check before TX submission
- Full audit logging with search

### 3. CLI Tool

```
cli/agentpay_cli/
└── main.py    # Command-line interface
```

**Commands:**
- `session` - Create new budget session
- `lock` - Lock funds in escrow
- `audit` - Search transaction logs

### 4. Audit Storage

**Database:** SQLite with FTS5 for full-text search

**Schema:**
```sql
CREATE TABLE audit_log (
    id INTEGER PRIMARY KEY,
    session_id TEXT,
    tx_id TEXT UNIQUE,
    amount INTEGER,
    service TEXT,
    vendor TEXT,
    status TEXT,
    metadata JSON,
    created_at INTEGER
);

CREATE VIRTUAL TABLE audit_fts USING fts5(
    session_id, tx_id, amount, service, vendor, status, metadata, created_at,
    content='audit_log'
);
```

## Data Flow

```
Agent Request → Budget Guard Check → Lock Funds in Escrow
                                         ↓
                                   Vendor Processing
                                         ↓
                                TX Success/Failure
                                         ↓
                              Release/Refund Funds
                                         ↓
                              Audit Log + Notification
```

## Security Model

| Threat | Mitigation |
|--------|------------|
| **Overspend** | Budget guard checks before TX |
| **Replay Attack** | Nonce per session + ZK proof |
| **API Key Leak** | Session-bound, time-limited |
| **Smart Contract Bug** | Formal verification, escrow cap |
| **Vendor Fraud** | Reputation scoring, dispute window |

## Deployment

### Devnet (v0.1)

- **Chain**: Solana Devnet
- **Contract**: Anchor program deployed to `Fg6PaFpoGXkYsidMpWTK6W2BeZ7FEfcYkg476zPFsLnS`
- **SDK**: Python 3.10+
- **Test Tools**: CLI + simple_tx.py example

### Mainnet (v1.0)

- **Chain**: Solana Mainnet
- **Contract**: Security-audited program
- **SDK**: Python + TypeScript + Rust
- **Monitoring**: Prometheus + Grafana

## API Reference

### MPPClient Methods

```python
class MPPClient:
    async def create_session(daily_budget, per_tx_limit) -> Session
    async def discover_api(vendor_url) -> APIInfo
    async def lock_funds(vendor_wallet, amount, service, metadata) -> TxSignature
```

### BudgetGuard Methods

```python
class BudgetGuard:
    def start_session(session_id, config) -> bool
    def check_budget(session_id, amount, service) -> Dict
    def record_transaction(tx_data) -> None
```

### AuditLogger Methods

```python
class AuditLogger:
    def log_transaction(tx_data) -> None
    def search(query, session_id, start_time, end_time) -> List[Tx]
    def get_session_txs(session_id) -> List[Tx]
```

## Future Work

- [ ] ZK-proof session gate (Halo2 + Circom)
- [ ] Multi-chain escrow (Ethereum L2, Base)
- [ ] Web dashboard (Next.js + Tailwind)
- [ ] TypeScript SDK
- [ ] WebSocket event streaming
- [ ] Insurance pool for contract bugs

---

**Version**: 0.1.0  
**Last Updated**: 2026-03-26 06:45 UTC
