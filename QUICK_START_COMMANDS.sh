#!/bin/bash
# QUICK START: AI Flutter Full-Stack Blueprint
# Execute commands in order to get the system running

set -e

PROJECT_ROOT="/home/devmahnx/ai-flutter-fullstack-blueprint"

echo "=========================================="
echo "AI Flutter Full-Stack Blueprint"
echo "System Ready: Quick Start Guide"
echo "=========================================="
echo ""

# Check prerequisites
echo "✓ Checking prerequisites..."
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 not found. Install from https://python.org"
    exit 1
fi
echo "  ✓ Python 3 found: $(python3 --version)"

echo ""
echo "=========================================="
echo "COMMAND 1: Run Counter App Locally"
echo "=========================================="
echo "cd $PROJECT_ROOT/mobile"
echo "flutter pub get"
echo "flutter run"
echo ""
echo "⏱ Time: 30 seconds"
echo "✓ Expected: App launches, counter works, theme toggles"
echo ""

echo "=========================================="
echo "COMMAND 2: Run Unit Tests"
echo "=========================================="
echo "cd $PROJECT_ROOT/mobile"
echo "flutter test"
echo ""
echo "⏱ Time: 10 seconds"
echo "✓ Expected: 8/8 tests pass"
echo ""

echo "=========================================="
echo "COMMAND 3: Test Quality Hooks"
echo "=========================================="
echo "cd $PROJECT_ROOT"
echo "python3 ai/hooks/security_scanner.py ."
echo "python3 ai/hooks/test_enforcer.py ."
echo ""
echo "⏱ Time: 2-3 seconds per hook"
echo "✓ Expected: JSON output with pass/warn/block status"
echo ""

echo "=========================================="
echo "COMMAND 4: Run Orchestrator (Full System)"
echo "=========================================="
echo "cd $PROJECT_ROOT"
echo "python3 ai/orchestrator.py ."
echo ""
echo "⏱ Time: 2 seconds"
echo "✓ Expected: Execution report at ai/execution_report.json"
echo ""

echo "=========================================="
echo "COMMAND 5: Set Up Local CI/CD"
echo "=========================================="
echo "cd $PROJECT_ROOT"
echo "bash setup_hooks.sh"
echo ""
echo "⏱ Time: 5 seconds"
echo "✓ Expected: Pre-commit hook installed, test commit validated"
echo ""

echo "=========================================="
echo "COMMAND 6: View Extracted Patterns"
echo "=========================================="
echo "cat $PROJECT_ROOT/ai/patterns/successful_patterns.md | head -50"
echo ""
echo "✓ Expected: 8 reusable patterns with examples"
echo ""

echo "=========================================="
echo "All Commands Ready"
echo "=========================================="
echo ""
echo "📚 Documentation:"
echo "  - FINAL_EXECUTION_CHECKPOINT.md - Detailed component breakdown"
echo "  - SYSTEM_READY.md - Full system status"
echo "  - ORDERS_EXECUTION_REPORT.md - Execution report"
echo ""
echo "✅ System Status: OPERATIONAL (95% complete)"
echo ""
echo "Next: Run commands above to validate system"
echo "=========================================="
