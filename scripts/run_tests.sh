#!/bin/bash

# Run unit and integration tests for AgentPay MPP

set -e

echo "🧪 Running AgentPay MPP Tests..."

# Python SDK tests
cd sdk/python
echo "➡️  Testing Python SDK..."
python -m pytest tests/ -v

if [ $? -ne 0 ]; then
    echo "❌ Python SDK tests failed"
    exit 1
fi

# Contract tests
cd ../..
cd contracts/escrow
echo "➡️  Testing Smart Contract..."
anchor test --provider.cluster devnet

if [ $? -ne 0 ]; then
    echo "❌ Contract tests failed"
    exit 1
fi

echo "✅ All tests passed!"
