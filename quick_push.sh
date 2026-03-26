#!/bin/bash
# 🚀 Quick GitHub Push Script
# Usage: ./quick_push.sh YOUR_GITHUB_USERNAME

set -e

echo "🎯 AgentPay - Quick GitHub Push"
echo "================================"

# Check if we're in the right directory
if [ ! -f "README.md" ]; then
    echo "❌ Error: README.md not found!"
    echo "Please run this script from: /root/.hermes/hermes-agent/agentpay-mpm"
    exit 1
fi

# Get GitHub username
if [ -z "$1" ]; then
    read -p "Enter your GitHub username: " GITHUB_USER
else
    GITHUB_USER=$1
fi

if [ -z "$GITHUB_USER" ]; then
    echo "❌ Error: GitHub username is required!"
    exit 1
fi

echo ""
echo "📋 Configuration:"
echo "   GitHub User: $GITHUB_USER"
echo "   Repository: agentpay"
echo "   Branch: main"
echo ""

# Check if remote already exists
if git remote get-url origin &> /dev/null; then
    echo "⚠️  Remote 'origin' already exists!"
    echo "   Current URL: $(git remote get-url origin)"
    read -p "Remove and add new remote? (y/n): " CONFIRM
    if [ "$CONFIRM" = "y" ] || [ "$CONFIRM" = "Y" ]; then
        git remote remove origin
        echo "✅ Removed old remote"
    else
        echo "❌ Aborted. Please configure remote manually."
        exit 0
    fi
fi

# Add remote
REPO_URL="git@github.com:${GITHUB_USER}/agentpay.git"
echo "➕ Adding remote: $REPO_URL"
git remote add origin "$REPO_URL"

# Verify
echo "🔍 Verifying remote..."
if ! git remote get-url origin &> /dev/null; then
    echo "❌ Failed to add remote!"
    exit 1
fi

echo ""
echo "🚀 Pushing to GitHub..."
git push -u origin main

echo ""
echo "🎉 SUCCESS! Your repository is live!"
echo ""
echo "📂 View your repository:"
echo "   https://github.com/${GITHUB_USER}/agentpay"
echo ""
echo "📚 Next steps:"
echo "   1. Visit the URL above to verify"
echo "   2. Add topics/tags in the repo settings"
echo "   3. Create a README preview (optional)"
echo "   4. Enable GitHub Discussions"
echo ""
echo "✨ Share it with the world!"
