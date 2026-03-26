"""
Simple example: Using AgentPay MPP to pay for an AI image generation API
"""

import asyncio
from agentpay.client import MPPClient
from agentpay.budget_guard import BudgetGuard, BudgetConfig

async def main():
    # Initialize client
    client = MPPClient(
        rpc_url="https://api.devnet.solana.com",
        escrow_program_id="Fg6PaFpoGXkYsidMpWTK6W2BeZ7FEfcYkg476zPFsLnS"
    )
    
    # Create session with budget guard
    session = client.create_session(
        daily_budget=5000,  # $50.00 in cents
        per_tx_limit=500,   # $5.00 per transaction
        cooldown_seconds=30,
        allowed_services=["image-generation"]
    )
    
    print(f"Session created: {session['session_id']}")
    
    # Set up budget guard
    config = BudgetConfig(
        daily_budget=5000,
        per_tx_limit=500,
        cooldown_seconds=30,
        allowed_services=["image-generation"]
    )
    guard = BudgetGuard(config)
    guard.start_session(session['session_id'])
    
    # Discover API endpoints (placeholder)
    vendor_url = "https://image-api.example.com"
    api_info = await client.discover_api(vendor_url)
    
    if api_info:
        print(f"Discovered services: {api_info['services']}")
        print(f"Pricing: {api_info['prices']}")
        
        # Lock funds for a transaction
        # (In real implementation, this would sign and submit tx)
        try:
            tx_sig = await client.lock_funds(
                vendor_wallet="vendor_pubkey_here",
                amount=10000000,  # 0.01 SOL in lamports
                service="image-generation",
                metadata={"prompt": "sunset, ocean", "resolution": "1024x1024"}
            )
            print(f"Transaction submitted: {tx_sig}")
            
            # Record in audit log
            guard.record_transaction(
                session_id=session['session_id'],
                amount=10000000,
                service="image-generation",
                vendor="image-api.example.com",
                status="completed"
            )
            
        except ValueError as e:
            print(f"Budget check failed: {e}")
    else:
        print("Failed to discover API")

if __name__ == "__main__":
    asyncio.run(main())
