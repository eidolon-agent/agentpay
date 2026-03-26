# 🚀 QUICK START: Devnet Testing (No Solana Install Required)

## Option 1: Test in Mock Mode ⭐ EASIEST
Use simulated MPP payments without real blockchain

```bash
cd /root/.hermes/hermes-agent/agentpay-mpm

# Run mock tests
python3 -c "
import os
os.environ['MPP_MODE'] = 'mock'
from sdk.python.test_budget_guard import run_mock_demo
run_mock_demo()
"

# Expected output:
# ✅ Mock MPP Payment: $1.50 locked
# ✅ Budget: $10.00 daily, $8.50 remaining  
# ✅ Audit record created
```

## Option 2: Install Solana CLI & Deploy to Devnet

### Step 1: Install Solana
```bash
curl --proto '=https' --tlsv1.2 -sSfL https://release.anza.xyz/stable/install | sh
source ~/.profile
```

### Step 2: Configure Devnet
```bash
solana config set --url devnet
solana-keygen new  # Create devnet wallet
solana airdrop 2   # Get free devnet SOL
```

### Step 3: Build & Deploy
```bash
cd /root/.hermes/hermes-agent/agentpay-mpm/programs/escrow
cargo build-bpf
solana program deploy target/deploy/escrow.so

# Copy the Program ID shown above!
```

### Step 4: Update Credentials
```bash
cd /root/.hermes/hermes-agent/agentpay-mpm
nano .env.devnet

# Replace <REPLACE_WITH_DEPLOYED_PROGRAM_ID> with your actual Program ID
# Then save
```

### Step 5: Test Real MPP Payment
```bash
export MPP_MODE=devnet
export WALLET_PATH=~/.config/solana/id.json
export SOLANA_RPC_URL=https://api.devnet.solana.com

python3 sdk/python/test_budget_guard.py --network devnet
```

## Option 3: Interactive Script (Recommended for Beginners)

```bash
cd /root/.hermes/hermes-agent/agentpay-mpm
chmod +x deploy_devnet.sh
./deploy_devnet.sh

# Script akan pandu lu step-by-step!
```

## Troubleshooting

### Error: "No Solana RPC connection"
```bash
# Test connection
solana health

# If fails, switch to public RPC
solana config set --url https://api.devnet.solana.com
```

### Error: "Insufficient SOL balance"
```bash
# Request more airdrop
solana airdrop 2 --url devnet

# Check balance
solana balance
```

### Error: "Program already deployed"
```bash
# Use upgrade instead
solana program upgrade target/deploy/escrow.so programs/escrow/src/program.rs
```

## What You'll Get

✅ **Mock Mode**: Instant testing, no SOL needed  
✅ **Devnet Mode**: Real blockchain, test with fake SOL  
✅ **Audit Trail**: SQLite database records all transactions  
✅ **Budget Guard**: Spend limits enforced automatically  
✅ **Hermes Skill**: Load with `hermes skill load mpp-research`

## Next After Devnet

1. **Mainnet Beta**: Deploy to production (requires real SOL)
2. **Web Dashboard**: Monitor sessions & payments visually
3. **ZK Privacy**: Add Halo2 proof layer
4. **Multi-Chain**: Extend to Ethereum/Polygon

---

**Rekomendasi gua:**
- **Mau cepet?** → Jalankan Option 1 (Mock Mode)
- **Mau production-ready?** → Ikuti Option 2 atau jalankan `./deploy_devnet.sh`

Semua jalur mengarah ke **SUCCESS**! 🚀
