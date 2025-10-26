#!/usr/bin/env bash
# GitHub Deployment Helper Script

echo "🚀 AI Disease Diagnosis System - GitHub Deployment Helper"
echo "========================================================"

echo "📋 Current Git Status:"
git status

echo ""
echo "📁 Files ready for deployment:"
ls -la

echo ""
echo "🔐 Authentication Required:"
echo "You need to authenticate with GitHub to push your code."
echo ""
echo "Option 1: Use Personal Access Token"
echo "1. Go to: https://github.com/settings/tokens"
echo "2. Generate new token with 'repo' permissions"
echo "3. Use token as password when prompted"
echo ""
echo "Option 2: Use GitHub CLI"
echo "1. Install GitHub CLI: brew install gh"
echo "2. Run: gh auth login"
echo "3. Follow the authentication flow"
echo ""

echo "🚀 To deploy, run:"
echo "git push -u origin main"
echo ""
echo "📱 Your repository will be available at:"
echo "https://github.com/Arjavv172004/Disease-Detection-and-Precaution"
echo ""
echo "✅ Project is ready for deployment!"
