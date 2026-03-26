#!/bin/bash

# Deploy escrow contract to Solana devnet

set -e

echo "🚀 Deploying AgentPay Escrow to Solana Devnet..."

# Check for Solana CLI
if ! command -v solana &> /dev/null; then
    echo "❌ Solana CLI not found. Install: https://docs.solana.com/cli/install-solana-cli-tools"
    exit 1
fi

# Check for Anchor CLI
if ! command -v anchor &> /dev/null; then
    echo "❌ Anchor CLI not found. Install: https://www.anchor-lang.com/docs/installation"
    exit 1
fi

# Setup devnet
solana config set --url devnet
solana config set --keypair ~/.config/solana/id.json

# Build contract
cd contracts/escrow
anchor build

# Deploy to devnet
echo "📦 Deploying to devnet..."
anchor deploy --provider.cluster devnet

# Get program ID
PROGRAM_ID=$(anchor idl show | grep -o '"address": "[^"]*"' | cut -d'"' -f4)
echo "✅ Escrow deployed to: $PROGRAM_ID"

# Save program ID for SDK
echo "$PROGRAM_ID" > ../../sdk/python/program_id.txt

cd ../..
echo "🎉 Deployment complete!"
