#!/usr/bin/env python3
"""
AgentPay CLI - Command-line tool for testing MPP transactions
"""

import argparse
import sys
from agentpay.client import MPPClient
from agentpay.budget_guard import BudgetGuard, BudgetConfig
from agentpay.audit import AuditLogger

def main():
    parser = argparse.ArgumentParser(description="AgentPay CLI")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Create session
    create_parser = subparsers.add_parser("session", help="Create a new session")
    create_parser.add_argument("--daily-budget", type=int, default=5000, help="Daily budget in USD cents")
    create_parser.add_argument("--per-tx-limit", type=int, default=500, help="Per-transaction limit")
    create_parser.add_argument("--cooldown", type=int, default=30, help="Cooldown in seconds")
    create_parser.add_argument("--services", nargs="+", default=[], help="Allowed services")
    
    # Lock funds
    lock_parser = subparsers.add_parser("lock", help="Lock funds in escrow")
    lock_parser.add_argument("--vendor", type=str, required=True, help="Vendor wallet address")
    lock_parser.add_argument("--amount", type=int, required=True, help="Amount in lamports")
    lock_parser.add_argument("--service", type=str, required=True, help="Service name")
    
    # Audit
    audit_parser = subparsers.add_parser("audit", help="Search audit log")
    audit_parser.add_argument("--query", type=str, help="Search query")
    audit_parser.add_argument("--session", type=str, help="Filter by session")
    
    args = parser.parse_args()
    
    if args.command == "session":
        config = BudgetConfig(args.daily_budget, args.per_tx_limit, args.cooldown, args.services)
        guard = BudgetGuard(config)
        session_id = f"session_{hex(id(guard))[-6:]}"
        guard.start_session(session_id)
        print(f"Session created: {session_id}")
        print(f"Daily budget: ${args.daily_budget/100}")
        print(f"Per tx limit: ${args.per_tx_limit/100}")
    
    elif args.command == "lock":
        # Placeholder for lock transaction
        print(f"Locking {args.amount} lamports for {args.service} from vendor {args.vendor}")
    
    elif args.command == "audit":
        audit = AuditLogger()
        if args.query:
            results = audit.search(args.query)
            for r in results:
                print(f"{r['tx_id']}: ${r['amount']/100} via {r['service']}")
        else:
            print("Usage: agentpay audit --query <search term>")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
