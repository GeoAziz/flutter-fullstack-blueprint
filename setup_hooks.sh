#!/bin/bash
# Setup CI/CD hooks locally
# Run this once after cloning the repository

set -e

REPO_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
GIT_HOOKS_DIR="$REPO_ROOT/.git/hooks"

echo "========================================="
echo "Setting up local CI/CD enforcement hooks"
echo "========================================="

# Create hooks directory if it doesn't exist
mkdir -p "$GIT_HOOKS_DIR"

# Setup pre-commit hook
echo ""
echo "Installing pre-commit hook..."

# Copy pre-commit hook
cp "$REPO_ROOT/.git_hooks_pre_commit.py" "$GIT_HOOKS_DIR/pre-commit"
chmod +x "$GIT_HOOKS_DIR/pre-commit"

echo "✓ Pre-commit hook installed"
echo "  Location: $GIT_HOOKS_DIR/pre-commit"

# Verify setup
echo ""
echo "Verifying setup..."

if [ -x "$GIT_HOOKS_DIR/pre-commit" ]; then
    echo "✓ Pre-commit hook is executable"
else
    echo "✗ Pre-commit hook is not executable"
    exit 1
fi

# Test run
echo ""
echo "Testing pre-commit hook..."
if python3 "$GIT_HOOKS_DIR/pre-commit" > /dev/null 2>&1; then
    echo "✓ Pre-commit hook works correctly"
else
    echo "⚠ Pre-commit hook test incomplete (may need Flutter/dependencies)"
fi

echo ""
echo "========================================="
echo "✓ Setup complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. On every commit, pre-commit hooks will:"
echo "   - Run security_scanner.py"
echo "   - Run pre_tool_use.py"
echo "   - Run test_enforcer.py (warnings only)"
echo ""
echo "2. To skip hooks (NOT RECOMMENDED):"
echo "   git commit --no-verify"
echo ""
echo "3. CI/CD Pipeline:"
echo "   - On push/PR: GitHub Actions runs full orchestrator"
echo "   - Location: .github/workflows/orchestrator_ci.yml"
echo ""
