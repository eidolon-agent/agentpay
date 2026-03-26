#!/usr/bin/env python3
"""
AgentPay MPP Demo - Full transaction flow simulation
"""

import time
from agentpay.budget_guard import BudgetGuard, BudgetConfig
from agentpay.audit import AuditLogger

def demo():
    print("🚀 AgentPay MPP Demo Starting...")
    print("=" * 50)
    
    # 1. Initialize with budget guard
    config = BudgetConfig(
        daily_budget=1000,  # $10.00 in cents
        per_tx_limit=200,   # $2.00 per transaction
        cooldown_seconds=5, # 5 seconds for demo
        allowed_services=["image-gen", "stt"]
    )
    
    guard = BudgetGuard(config, db_path="demo_audit.db")
    audit = AuditLogger("demo_audit.db")
    
    # 2. Create session
    session_id = "demo_session_001"
    guard.start_session(session_id)
    print(f"✅ Session created: {session_id}")
    print(f"   Daily Budget: ${config.daily_budget/100:.2f}")
    print(f"   Per-TX Limit: ${config.per_tx_limit/100:.2f}")
    print(f"   Allowed Services: {config.allowed_services}")
    print()
    
    # 3. Simulate transactions
    transactions = [
        {"amount": 50, "service": "image-gen", "vendor": "img-api.example.com"},
        {"amount": 30, "service": "stt", "vendor": "stt-service.mpp"},
        {"amount": 150, "service": "image-gen", "vendor": "img-api.example.com"},
        {"amount": 250, "service": "image-gen", "vendor": "img-api.example.com"},  # Should fail - exceeds limit
        {"amount": 100, "service": "web-search", "vendor": "search.example.com"},  # Should fail - service not allowed
    ]
    
    print("⏳ Processing transactions...")
    print("-" * 50)
    
    for i, tx in enumerate(transactions, 1):
        print(f"\nTX #{i}: ${tx['amount']/100:.2f} for {tx['service']}")
        
        # Check budget
        result = guard.check_budget(session_id, tx['amount'], tx['service'])
        
        if result["allowed"]:
            # Record transaction
            guard.record_transaction(
                session_id=session_id,
                amount=tx['amount'],
                service=tx['service'],
                vendor=tx['vendor'],
                status="completed"
            )
            
            # Log to audit
            audit.log_transaction({
                "tx_id": f"{session_id}_{i}",
                "session_id": session_id,
                "amount": tx['amount'],
                "service": tx['service'],
                "vendor": tx['vendor'],
                "status": "completed",
                "metadata": {"demo": True}
            })
            
            print(f"   ✅ APPROVED - Remaining: ${result['remaining']/100:.2f}")
        else:
            reason = result["reason"]
            # Log failed transaction
            audit.log_transaction({
                "tx_id": f"{session_id}_{i}_FAILED",
                "session_id": session_id,
                "amount": tx['amount'],
                "service": tx['service'],
                "vendor": tx['vendor'],
                "status": "blocked",
                "metadata": {"reason": reason, "demo": True}
            })
            print(f"   ❌ BLOCKED - {reason}")
        
        # Small delay to avoid cooldown issues
        time.sleep(0.1)
    
    print()
    print("=" * 50)
    print("📊 Demo Summary")
    print("-" * 50)
    
    # Search audit log
    print("\n🔍 Searching audit log for 'image-gen'...")
    results = audit.search("image-gen", session_id=session_id)
    for r in results:
        status = "✅" if r["status"] == "completed" else "❌"
        print(f"   {status} ${r['amount']/100:.2f} - {r['service']}")
    
    print(f"\nTotal processed: {len(transactions)}")
    print(f"Successful: {len([t for t in results if t['status'] == 'completed'])}")
    print(f"Blocked: {len([t for t in results if t['status'] == 'blocked'])}")
    
    print("\n🎉 Demo complete! Check demo_audit.db for full logs.")

if __name__ == "__main__":
    demo()
