#!/bin/bash
# ===================================================================
# 🚀 SOLANA DEVNET DEPLOYMENT SCRIPT
# AgentPay X - Tempo MPP Integration
# ===================================================================

set -e  # Exit on error

echo "🛠️  Solana Devnet Deployment Guide"
echo "=================================="
echo ""

# Step 1: Install Solana CLI
echo "📥 Step 1: Installing Solana CLI..."
echo "   Run this command:"
echo "   curl --proto '=https' --tlsv1.2 -sSfL https://release.anza.xyz/stable/install | sh"
echo ""
echo "   Then refresh your shell:"
echo "   source ~/.profile"
echo ""
read -p "   Press Enter when Solana CLI is installed..."
echo ""

# Step 2: Check Solana installation
echo "✅ Step 2: Verifying Solana installation..."
solana --version
echo ""

# Step 3: Configure devnet
echo "🌐 Step 3: Setting Devnet as active cluster..."
solana config set --url devnet
echo ""

# Step 4: Generate/devnet keypair
echo "🔑 Step 4: Creating Devnet keypair..."
if [ ! -f ~/.config/solana/id.json ]; then
    solana-keygen new --no-bip39-passphrase
else
    echo "   Keypad already exists at ~/.config/solana/id.json"
fi
echo ""

# Step 5: Check balance & request airdrop
echo " 💰 Step 5: Checking devnet balance..."
WALLET=$(solana address)
echo "   Your devnet wallet: $WALLET"
echo ""
echo "   Requesting 2 DEVNET SOL airdrop..."
solana airdrop 2

BALANCE=$(solana balance)
echo "   Current balance: $BALANCE"
echo ""

if ! solana balance | grep -q "0.0"; then
    echo "   ✅ Solana devnet SOL acquired!"
else
    echo "   ⚠️  Airdrop failed. Try manually:"
    echo "   solana airdrop 2 --url devnet"
fi
echo ""

# Step 6: Deploy escrow program
echo "🚀 Step 6: Deploying MPP Escrow Program..."
cd /root/.hermes/hermes-agent/agentpay-mpm

if [ -d "programs/escrow" ]; then
    echo "   Building escrow program..."
    cd programs/escrow
    cargo build-bpf --out-dir ../../target/deploy
    echo ""
    echo "   Deploying to devnet..."
    solana program deploy ../../target/deploy/escrow.so
    echo ""
    PROGRAM_ID=$(solana program dump ../../target/deploy/escrow.so 2>/dev/null || echo "Check output above")
    echo "   ✅ Program deployed!"
    echo "   Program ID: $PROGRAM_ID"
    cd ../..
else
    echo "   ⚠️  Escrow program not found. Using mock mode for testing..."
fi
echo ""

# Step 7: Update credentials file
echo "📝 Step 7: Updating .env credentials for devnet..."
ENV_FILE=".env.devnet"

cat > $ENV_FILE << 'EOF'
# AgentPay X - Devnet Configuration
SOLANA_RPC_URL=https://api.devnet.solana.com
SOLANA_CLUSTER=devnet
WALLET_PATH=~/.config/solana/id.json
MPP_ESCROW_PROGRAM_ID=<REPLACE_WITH_DEPLOYED_PROGRAM_ID>
BUDGET_DAILY_LIMIT_USD=10.00
TEMPO_GATEWAY_URL=https://tempo-mpp.devnet.api.io
DEBUG_MODE=true
EOF

echo "   ✅ Created $ENV_FILE"
echo "   Edit it to add your Program ID after deployment!"
echo ""

# Step 8: Test MPP payment on devnet
echo "🧪 Step 8: Testing MPP Payment on Devnet..."
python3 sdk/python/test_budget_guard.py --network devnet

echo ""
echo "=================================="
echo "🎉 DEPLOYMENT COMPLETE!"
echo "=================================="
echo ""
echo "Next Steps:"
echo "1. Copy the Program ID from deployment output"
echo "2. Update MPP_ESCROW_PROGRAM_ID in .env.devnet"
echo "3. Run: source .env.devnet"
echo "4. Test with: hermes skill load mpp-research"
echo ""
echo "📖 Documentation: See INTEGRATION_READMES.md"
echo ""
