#!/usr/bin/env python3
"""
MPP Research Skill Runner
Load this skill in Hermes to research topics and pay for APIs autonomously
"""

import argparse
import asyncio
import json
import os
import sys

# Add parent to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'sdk', 'python'))

from agentpay.client import MPPClient
from agentpay.budget_guard import BudgetGuard, BudgetConfig
from agentpay.audit import AuditLogger

async def research_x(query: str, limit: int = 20) -> dict:
    """Research topic on X using x-cli"""
    print(f"🔍 Researching: {query}")
    
    cmd = ["x-cli", "tweet", "search", query]
    try:
        import subprocess
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            tweets = [line for line in result.stdout.strip().split('\n') if line]
            return {"success": True, "tweets": tweets, "count": len(tweets)}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}

async def pay_and_process(vendor: str, service: str, amount: int, session):
    """Pay vendor via MPP and process result"""
    print(f"💰 Paying ${amount/100:.2f} to {vendor}")
    
    # Mock payment flow (real implementation needs contract + SDK)
    tx_sig = f"mock_tx_{os.urandom(4).hex()}"
    
    # Record in audit
    session["audit"].log_transaction({
        "tx_id": tx_sig,
        "session_id": session["id"],
        "amount": amount,
        "service": service,
        "vendor": vendor,
        "status": "completed",
        "metadata": {"research_query": session["query"]}
    })
    
    return {"tx_signature": tx_sig, "amount": amount}

async def main(query: str, vendor: str, service: str, budget: int = 500):
    """Main workflow: Research → Pay → Report"""
    
    # Init session
    session_id = f"mpp_{os.urandom(6).hex()}"
    config = BudgetConfig(
        daily_budget=budget * 2,
        per_tx_limit=budget,
        cooldown_seconds=5,
        allowed_services=[service]
    )
    
    audit = AuditLogger("mpp_audit.db")
    guard = BudgetGuard(config, db_path=":memory:")
    guard.start_session(session_id)
    
    session = {
        "id": session_id,
        "query": query,
        "audit": audit,
        "guard": guard,
        "config": config
    }
    
    print(f"🚀 MPP Research Agent Started")
    print(f"   Session: {session_id}")
    print(f"   Budget: ${budget/100:.2f}")
    print(f"   Query: {query}")
    print(f"   Vendor: {vendor}")
    print()
    
    # Phase 1: Research
    research_result = await research_x(query)
    
    if not research_result["success"]:
        print(f"❌ Research failed: {research_result['error']}")
        return
    
    print(f"✅ Research complete: {research_result['count']} tweets")
    
    # Show sample tweets
    if research_result["tweets"]:
        print("\n📋 Sample tweets:")
        for i, tweet in enumerate(research_result["tweets"][:3], 1):
            print(f"   {i}. {tweet[:80]}...")
    
    # Phase 2: Payment
    check = guard.check_budget(session_id, budget, service)
    if not check["allowed"]:
        print(f"❌ Budget check failed: {check['reason']}")
        return
    
    payment_result = await pay_and_process(
        vendor=vendor,
        service=service,
        amount=budget,
        session=session
    )
    
    # Record payment
    guard.record_transaction(
        session_id=session_id,
        amount=budget,
        service=service,
        vendor=vendor,
        status="completed"
    )
    
    print(f"\n✅ Payment complete: {payment_result['tx_signature']}")
    print(f"   Amount: ${budget/100:.2f}")
    print(f"   Remaining: ${check['remaining']/100:.2f}")
    
    # Generate final report
    report = {
        "status": "success",
        "session_id": session_id,
        "research": {
            "query": query,
            "tweets_found": research_result["count"],
            "sample_tweets": research_result["tweets"][:2]
        },
        "payment": {
            "vendor": vendor,
            "service": service,
            "amount_cents": budget,
            "tx_signature": payment_result["tx_signature"]
        },
        "budget": {
            "daily_budget": config.daily_budget / 100,
            "spent": budget / 100,
            "remaining": check["remaining"] / 100
        }
    }
    
    print("\n📊 Final Report:")
    print(json.dumps(report, indent=2))
    
    # Save to file
    with open(f"mpp_report_{session_id}.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print(f"\n💾 Report saved: mpp_report_{session_id}.json")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MPP Research Skill")
    parser.add_argument("--query", type=str, required=True, help="Search query for X")
    parser.add_argument("--vendor", type=str, default="https://demo-api.mpp.io", help="Vendor URL")
    parser.add_argument("--service", type=str, default="research", help="Service name")
    parser.add_argument("--budget", type=int, default=500, help="Budget in cents")
    
    args = parser.parse_args()
    
    asyncio.run(main(args.query, args.vendor, args.service, args.budget))
