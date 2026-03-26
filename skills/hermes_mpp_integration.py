#!/usr/bin/env python3
"""
Hermes Agent + AgentPay MPP Integration
Autonomous research-to-payment workflow
"""

import asyncio
import json
import os
import subprocess
from typing import Optional, Dict, Any

# AgentPay imports
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sdk.python.agentpay.client import MPPClient
from sdk.python.agentpay.budget_guard import BudgetGuard, BudgetConfig
from sdk.python.agentpay.audit import AuditLogger

class HermesMPPAgent:
    """Hermes agent wrapper with MPP payment capabilities"""
    
    def __init__(self, wallet_path: str = None):
        self.client = MPPClient(wallet_path=wallet_path)
        self.gear = None
        self.audit = AuditLogger("hermes_audit.db")
        self.session_id = None
        
    def init_budget(self, daily_budget: int = 5000, per_tx_limit: int = 500):
        """Initialize session with budget guard"""
        self.session_id = f"hermes_mpp_{os.urandom(6).hex()}"
        config = BudgetConfig(
            daily_budget=daily_budget,
            per_tx_limit=per_tx_limit,
            cooldown_seconds=30,
            allowed_services=["research", "web-search", "image-gen", "stt"]
        )
        self.gear = BudgetGuard(config, db_path="hermes_audit.db")
        self.gear.start_session(self.session_id)
        print(f"✅ Budget init: {self.session_id}")
        print(f"   Daily: ${daily_budget/100}, Per-TX: ${per_tx_limit/100}")
        
    async def research_x_topic(self, query: str, limit: int = 20) -> Dict[str, Any]:
        """Research topic on X using xitter CLI"""
        print(f"🔍 Researching: {query}")
        
        # Set credentials
        env = os.environ.copy()
        xitter_cmd = [
            "x-cli", "tweet", "search", query, "--max", str(limit)
        ]
        
        try:
            result = subprocess.run(
                xitter_cmd,
                capture_output=True,
                text=True,
                env=env,
                timeout=30
            )
            
            if result.returncode == 0:
                tweets = result.stdout
                return {"success": True, "tweets": tweets.split('\n'), "count": len(tweets.split('\n'))}
            else:
                return {"success": False, "error": result.stderr}
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "Timeout"}
    
    async def call_vendor_api(self, vendor_url: str, service: str, 
                             payload: Dict, amount: int) -> Optional[str]:
        """Discover, validate, and pay for API call"""
        
        # 1. Budget check
        check = self.gear.check_budget(self.session_id, amount, service)
        if not check["allowed"]:
            print(f"❌ Budget check failed: {check['reason']}")
            return None
        
        # 2. Discover API
        print(f"🔎 Discovering: {vendor_url}")
        api_info = await self.client.discover_api(vendor_url)
        
        if not api_info:
            print("❌ API discovery failed")
            return None
        
        # 3. Lock funds
        print(f"💰 Locking ${amount/100:.2f} for {service}")
        try:
            tx_sig = await self.client.lock_funds(
                vendor_wallet=api_info.get('vendor_wallet', 'unknown'),
                amount=amount,
                service=service,
                metadata={"payload": payload, "session": self.session_id}
            )
            
            # 4. Record audit
            self.gear.record_transaction(
                self.session_id, amount, service, vendor_url, "completed"
            )
            self.audit.log_transaction({
                "tx_id": tx_sig,
                "session_id": self.session_id,
                "amount": amount,
                "service": service,
                "vendor": vendor_url,
                "status": "completed",
                "metadata": payload
            })
            
            return tx_sig
            
        except Exception as e:
            print(f"❌ TX failed: {e}")
            return None
    
    async def autonomous_workflow(self, research_query: str, 
                                  vendor_url: str, service: str,
                                  payload: Dict, max_budget: int = 500) -> Dict:
        """Full autonomous research → payment workflow"""
        print(f"🚀 Starting autonomous workflow: {research_query}")
        
        # Phase 1: Research
        research_result = await self.research_x_topic(research_query)
        
        if not research_result["success"]:
            return {"status": "failure", "reason": "Research failed"}
        
        print(f"✅ Research complete: {research_result['count']} tweets found")
        
        # Phase 2: Payment
        tx_sig = await self.call_vendor_api(
            vendor_url=vendor_url,
            service=service,
            payload=payload,
            amount=max_budget
        )
        
        if tx_sig:
            return {
                "status": "success",
                "research_count": research_result["count"],
                "tx_signature": tx_sig,
                "amount_paid": max_budget
            }
        else:
            return {"status": "failure", "reason": "Payment failed"}

def main():
    """Demo autonomous workflow"""
    import asyncio
    
    # Initialize
    agent = HermesMPPAgent()
    agent.init_budget(daily_budget=2000, per_tx_limit=500)
    
    # Run workflow
    async def run_demo():
        result = await agent.autonomous_workflow(
            research_query="Tempo MPP machine payments",
            vendor_url="https://demo-api.example.com",
            service="research",
            payload={"topic": "agent economy", "action": "pay_for_api"},
            max_budget=100
        )
        print(json.dumps(result, indent=2))
    
    asyncio.run(run_demo())

if __name__ == "__main__":
    main()
