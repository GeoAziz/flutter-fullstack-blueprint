#!/usr/bin/env python3
"""
Pre-commit hook runner
Runs locally before commits to enforce quality gates.

Usage:
  1. Copy this file to .git/hooks/pre-commit
  2. chmod +x .git/hooks/pre-commit
  3. Hooks will run automatically on `git commit`
"""

import subprocess
import sys
import os
from pathlib import Path
import json


def run_hook(hook_path: str, workspace_root: str) -> bool:
    """Run a single hook and return success/failure."""
    try:
        result = subprocess.run(
            [sys.executable, hook_path, workspace_root],
            capture_output=True,
            text=True,
            timeout=30,
        )
        
        # Parse JSON output
        try:
            output = json.loads(result.stdout)
            status = output.get("status", "unknown")
            
            hook_name = Path(hook_path).stem
            
            if status == "blocked":
                print(f"✗ {hook_name}: BLOCKED")
                print(json.dumps(output, indent=2))
                return False
            elif status == "approved" or status == "passed":
                print(f"✓ {hook_name}: Approved")
                return True
            else:
                print(f"⚠ {hook_name}: {status}")
                return True  # Don't block on warnings
        
        except json.JSONDecodeError:
            print(f"⚠ {Path(hook_path).stem}: Could not parse output")
            print(result.stdout[:200])
            return True
    
    except subprocess.TimeoutExpired:
        print(f"✗ Hook timeout: {hook_path}")
        return False
    except Exception as e:
        print(f"✗ Hook error: {e}")
        return False


def main():
    """Entry point for pre-commit hook."""
    workspace_root = os.getcwd()
    hooks_dir = Path(workspace_root) / "ai" / "hooks"
    
    print("=" * 60)
    print("PRE-COMMIT QUALITY GATES")
    print("=" * 60)
    
    # Critical hooks that block commit
    critical_hooks = [
        "security_scanner.py",
        "pre_tool_use.py",
    ]
    
    # Warning hooks (don't block)
    warning_hooks = [
        "test_enforcer.py",
    ]
    
    all_passed = True
    
    print("\n[CRITICAL CHECKS]")
    for hook_file in critical_hooks:
        hook_path = hooks_dir / hook_file
        if hook_path.exists():
            if not run_hook(str(hook_path), workspace_root):
                all_passed = False
    
    print("\n[QUALITY CHECKS]")
    for hook_file in warning_hooks:
        hook_path = hooks_dir / hook_file
        if hook_path.exists():
            run_hook(str(hook_path), workspace_root)
    
    print("\n" + "=" * 60)
    
    if not all_passed:
        print("✗ COMMIT BLOCKED: Fix issues above and try again")
        print("=" * 60)
        return 1
    else:
        print("✓ All critical checks passed - commit approved")
        print("=" * 60)
        return 0


if __name__ == "__main__":
    sys.exit(main())
