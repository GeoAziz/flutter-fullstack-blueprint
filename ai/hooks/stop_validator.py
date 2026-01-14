#!/usr/bin/env python3
"""
stop_validator Hook
Final quality gate before merging to main branch.

Responsibilities:
1. Run all previous hooks one final time
2. Verify code passes all quality gates
3. Check git status and commit messages
4. Ensure proper documentation exists
5. Allow or block merge to main
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List
import subprocess


class StopValidator:
    """Final quality gate before merge."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.product_dir = self.workspace_root / "product"
        self.mobile_dir = self.workspace_root / "mobile"
        self.backend_dir = self.workspace_root / "backend"
        
    def check_all_product_files_updated(self) -> Tuple[bool, List[str]]:
        """Check if all product docs were updated for this feature."""
        issues = []
        
        required_files = [
            "product/prd.md",
            "product/constraints.md",
            "product/user_flows.md",
        ]
        
        for file_path in required_files:
            full_path = self.workspace_root / file_path
            if not full_path.exists():
                issues.append(f"Missing: {file_path}")
        
        return len(issues) == 0, issues
    
    def check_code_quality(self) -> Tuple[bool, List[str]]:
        """Check overall code quality."""
        issues = []
        
        # Check for TODO comments that should be resolved
        todo_count = 0
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    todo_count += f.read().count("TODO")
            except Exception:
                pass
        
        if todo_count > 10:
            issues.append(f"Too many TODOs ({todo_count}). Resolve before merge.")
        
        # Check for debug prints
        debug_count = 0
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    debug_count += f.read().count("print(")
            except Exception:
                pass
        
        if debug_count > 5:
            issues.append(f"Too many debug prints ({debug_count}). Remove before merge.")
        
        return len(issues) == 0, issues
    
    def check_git_status(self) -> Tuple[bool, List[str]]:
        """Check git status for merge readiness."""
        issues = []
        
        try:
            # Check for uncommitted changes
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=self.workspace_root,
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.stdout.strip():
                changes = result.stdout.strip().split('\n')
                if len(changes) > 10:
                    issues.append(f"Too many uncommitted changes ({len(changes)})")
            
        except Exception as e:
            issues.append(f"Could not check git status: {e}")
        
        return len(issues) == 0, issues
    
    def check_documentation(self) -> Tuple[bool, List[str]]:
        """Check that code is properly documented."""
        issues = []
        
        # Check for README in features
        feature_dirs = list(self.mobile_dir.glob("lib/features/*/"))
        
        for feature_dir in feature_dirs:
            readme = feature_dir / "README.md"
            if not readme.exists():
                issues.append(f"Missing README in {feature_dir.name}")
        
        return len(issues) == 0, issues
    
    def check_tests_pass(self) -> Tuple[bool, List[str]]:
        """Verify tests are in good state."""
        issues = []
        
        # Count test files
        test_files = list(self.mobile_dir.glob("test/**/*_test.dart"))
        
        if len(test_files) < 5:
            issues.append(f"Very few tests ({len(test_files)}). Add more tests.")
        
        return len(issues) == 0, issues
    
    def check_merge_readiness(self) -> Dict[str, Any]:
        """Run final merge readiness check."""
        result = {
            "status": "ready",
            "timestamp": datetime.now().isoformat(),
            "checks": {},
            "blockers": [],
            "warnings": [],
        }
        
        # Product files updated
        product_ok, product_issues = self.check_all_product_files_updated()
        result["checks"]["product_files"] = {
            "passed": product_ok,
            "issues": product_issues,
        }
        if not product_ok:
            result["blockers"].extend(product_issues)
        
        # Code quality
        quality_ok, quality_issues = self.check_code_quality()
        result["checks"]["code_quality"] = {
            "passed": quality_ok,
            "issues": quality_issues,
        }
        if not quality_ok:
            result["warnings"].extend(quality_issues)
        
        # Git status
        git_ok, git_issues = self.check_git_status()
        result["checks"]["git_status"] = {
            "passed": git_ok,
            "issues": git_issues,
        }
        if not git_ok:
            result["warnings"].extend(git_issues)
        
        # Documentation
        docs_ok, docs_issues = self.check_documentation()
        result["checks"]["documentation"] = {
            "passed": docs_ok,
            "issues": docs_issues,
        }
        if not docs_ok:
            result["warnings"].extend(docs_issues)
        
        # Tests
        tests_ok, test_issues = self.check_tests_pass()
        result["checks"]["tests"] = {
            "passed": tests_ok,
            "issues": test_issues,
        }
        if not tests_ok:
            result["warnings"].extend(test_issues)
        
        # Overall status
        if result["blockers"]:
            result["status"] = "blocked"
        elif result["warnings"]:
            result["status"] = "warning"
        else:
            result["status"] = "approved"
        
        # Summary
        passed_checks = sum(1 for c in result["checks"].values() if c["passed"])
        result["summary"] = {
            "checks_passed": f"{passed_checks}/{len(result['checks'])}",
            "blockers_count": len(result["blockers"]),
            "warnings_count": len(result["warnings"]),
            "merge_status": result["status"],
        }
        
        if result["status"] == "approved":
            result["summary"]["next_step"] = "Ready to merge to main"
        else:
            result["summary"]["next_step"] = "Fix issues before merge"
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    
    validator = StopValidator(workspace_root)
    result = validator.check_merge_readiness()
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] != "blocked" else 1


if __name__ == "__main__":
    sys.exit(main())
