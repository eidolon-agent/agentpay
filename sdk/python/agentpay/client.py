import json
import os
from typing import Optional, Dict, Any
from solders.pubkey import Pubkey
from solders.keypair import Keypair
from solders.transaction import VersionedTransaction
from solana.rpc.api import Client as SolanaClient
from solana.rpc.types import TxOpts

class MPPClient:
    """Main client for interacting with AgentPay MPP escrow contracts."""
    
    def __init__(
        self,
        wallet_path: str = None,
        rpc_url: str = "https://api.devnet.solana.com",
        escrow_program_id: str = None
    ):
        self.rpc_client = SolanaClient(rpc_url)
        
        # Load wallet
        if wallet_path:
            with open(wallet_path, 'r') as f:
                secret_key = json.load(f)
            self.wallet = Keypair.from_bytes(bytes(secret_key))
        else:
            self.wallet = Keypair.generate()
        
        self.escrow_program_id = Pubkey.from_string(
            escrow_program_id or "Fg6PaFpoGXkYsidMpWTK6W2BeZ7FEfcYkg476zPFsLnS"
        )
        
        self.session_id: Optional[str] = None
        self.daily_budget_used = 0
        self.last_tx_time = 0
        
    def create_session(
        self,
        daily_budget: int,
        per_tx_limit: int,
        cooldown_seconds: int = 30,
        allowed_services: list = None
    ) -> Dict[str, Any]:
        """Create a new payment session with budget guard."""
        self.session_id = f"session_{os.urandom(8).hex()}"
        self.daily_budget = daily_budget
        self.per_tx_limit = per_tx_limit
        self.cooldown_seconds = cooldown_seconds
        self.allowed_services = allowed_services or []
        self.daily_budget_used = 0
        
        return {
            "session_id": self.session_id,
            "daily_budget": daily_budget,
            "per_tx_limit": per_tx_limit,
            "allowed_services": self.allowed_services
        }
    
    async def discover_api(self, vendor_url: str) -> Optional[Dict[str, Any]]:
        """Auto-discover MPP-compatible API via llms.txt."""
        import aiohttp
        
        try:
            async with aiohttp.ClientSession() as session:
                # Fetch llms.txt
                async with session.get(f"{vendor_url}/llms.txt") as resp:
                    if resp.status == 200:
                        llms_txt = await resp.text()
                        # Parse services and pricing
                        services = self._parse_llms_txt(llms_txt)
                        
                        # Fetch pricing
                        async with session.get(f"{vendor_url}/v1/prices") as price_resp:
                            if price_resp.status == 200:
                                prices = await price_resp.json()
                                return {"services": services, "prices": prices}
        except Exception as e:
            print(f"Discovery failed: {e}")
            return None
    
    def _parse_llms_txt(self, content: str) -> list:
        """Simple parser for llms.txt format."""
        services = []
        for line in content.split('\n'):
            if line.startswith('- /v1/'):
                services.append(line.strip('- ').strip())
        return services
    
    async def lock_funds(
        self,
        vendor_wallet: str,
        amount: int,  # in lamports
        service: str,
        metadata: Dict[str, Any] = None
    ) -> Optional[str]:
        """Lock funds in escrow for a transaction."""
        if not self.session_id:
            raise RuntimeError("No active session. Call create_session first.")
        
        # Budget checks
        if self.daily_budget_used + amount > self.daily_budget:
            raise ValueError("Daily budget exceeded")
        
        if amount > self.per_tx_limit:
            raise ValueError("Per-transaction limit exceeded")
        
        now = os.popen("date +%s").read().strip()
        if int(now) - self.last_tx_time < self.cooldown_seconds:
            raise ValueError("Cooldown period not elapsed")
        
        # Build transaction
        # (Simplified - in real implementation, use anchor-py to build instruction)
        ix = self._build_lock_instruction(
            agent=self.wallet.pubkey(),
            vendor=Pubkey.from_string(vendor_wallet),
            amount=amount,
            session_key=self.session_id.encode(),
            service=service,
            metadata=metadata
        )
        
        tx = VersionedTransaction.new_with_blockhash(
            [ix],
            self.wallet,
            self.rpc_client.get_latest_blockhash().value.blockhash
        )
        
        sig = self.rpc_client.send_transaction(
            tx,
            opts=TxOpts(skip_preflight=True)
        )
        
        # Update budget
        self.daily_budget_used += amount
        self.last_tx_time = int(now)
        
        return sig.value.signature
    
    def _build_lock_instruction(self, **kwargs):
        """Build the lock instruction (placeholder)."""
        # In real implementation, this would use anchor-py
        # to call the escrow contract
        pass
