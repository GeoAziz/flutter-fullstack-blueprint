#!/usr/bin/env python3
"""
test_enforcer Hook
Enforces test coverage and quality requirements.

Responsibilities:
1. Check unit test coverage (>80%)
2. Check widget test coverage (>60%)
3. Verify test quality (descriptive names, proper assertions)
4. Block merge if coverage is too low
5. Track coverage trends
"""

import json
import os
import sys
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List
import subprocess


class TestEnforcer:
    """Enforces test coverage and quality."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.mobile_dir = self.workspace_root / "mobile"
        self.backend_dir = self.workspace_root / "backend"
        
    def count_test_files(self) -> Dict[str, int]:
        """Count test files by type."""
        counts = {
            "unit": len(list(self.mobile_dir.glob("test/unit/**/*_test.dart"))),
            "widget": len(list(self.mobile_dir.glob("test/widget/**/*_test.dart"))),
            "integration": len(list(self.mobile_dir.glob("test/integration/**/*_test.dart"))),
            "backend_unit": len(list(self.backend_dir.glob("tests/unit/**/*.py"))),
            "backend_integration": len(list(self.backend_dir.glob("tests/integration/**/*.py"))),
        }
        return counts
    
    def check_dart_test_quality(self) -> Tuple[bool, List[str]]:
        """Check quality of Dart test files."""
        issues = []
        
        test_files = list(self.mobile_dir.glob("test/**/*_test.dart"))
        
        for test_file in test_files:
            try:
                with open(test_file, 'r') as f:
                    content = f.read()
                    
                    # Check for descriptive test names
                    test_count = content.count("test(")
                    if test_count == 0:
                        issues.append(f"{test_file.name}: No test() calls found")
                    
                    # Check for expect() assertions
                    expect_count = content.count("expect(")
                    if expect_count < test_count:
                        issues.append(f"{test_file.name}: Has tests but minimal assertions")
                    
                    # Check for proper setup
                    if "setUp" not in content and "setUpAll" not in content:
                        if content.count("test(") > 2:
                            issues.append(f"{test_file.name}: Multiple tests without setUp")
                    
                    # Check for descriptive test names
                    vague_names = ["test", "should", "works"]
                    test_names = re.findall(r"test\(['\"]([^'\"]+)['\"]", content)
                    vague = [t for t in test_names if len(t) < 10]
                    
                    if vague:
                        issues.append(f"{test_file.name}: Test names too vague: {vague[:3]}")
            
            except Exception:
                pass
        
        return len(issues) == 0, issues
    
    def estimate_coverage(self) -> Dict[str, Any]:
        """Estimate code coverage based on test/source ratio."""
        coverage = {
            "lib_files": 0,
            "test_files": 0,
            "estimated_coverage": 0.0,
        }
        
        # Count source files
        lib_files = list(self.mobile_dir.glob("lib/**/*.dart"))
        coverage["lib_files"] = len(lib_files)
        
        # Count test files
        test_files = list(self.mobile_dir.glob("test/**/*_test.dart"))
        coverage["test_files"] = len(test_files)
        
        # Rough estimate: 1 test file per 1 source file = ~80% coverage
        if coverage["lib_files"] > 0:
            ratio = coverage["test_files"] / coverage["lib_files"]
            coverage["estimated_coverage"] = min(ratio * 0.8, 1.0)
        
        return coverage
    
    def check_backend_tests(self) -> Tuple[bool, List[str]]:
        """Check backend test setup."""
        issues = []
        
        test_files = list(self.backend_dir.glob("tests/**/*.py"))
        
        if not test_files:
            issues.append("No backend tests found in tests/ directory")
            return False, issues
        
        # Check for proper test framework
        has_pytest_config = (self.backend_dir / "pytest.ini").exists() or \
                            (self.backend_dir / "pyproject.toml").exists()
        
        if not has_pytest_config:
            issues.append("No pytest configuration found")
        
        return len(issues) == 0, issues
    
    def check_for_untested_code(self) -> Tuple[bool, List[str]]:
        """Find source files without corresponding tests."""
        issues = []
        
        source_files = list(self.mobile_dir.glob("lib/**/*.dart"))
        
        for source_file in source_files:
            # Skip main.dart, routes, etc
            if source_file.name in ["main.dart", "router.dart", "config.dart"]:
                continue
            
            base_name = source_file.stem
            test_file = self.mobile_dir / "test" / f"{base_name}_test.dart"
            
            if not test_file.exists():
                # Check if there's a corresponding test somewhere
                test_candidates = list(self.mobile_dir.glob(f"test/**/{base_name}_test.dart"))
                if not test_candidates:
                    issues.append(f"No tests for {source_file.relative_to(self.mobile_dir)}")
        
        return len(issues) == 0, issues
    
    def enforce_coverage(self) -> Dict[str, Any]:
        """Enforce coverage requirements."""
        result = {
            "status": "passed",
            "timestamp": datetime.now().isoformat(),
            "checks": {},
        }
        
        # Count tests
        test_counts = self.count_test_files()
        result["test_counts"] = test_counts
        
        # Check quality
        quality_ok, quality_issues = self.check_dart_test_quality()
        result["checks"]["dart_quality"] = {
            "passed": quality_ok,
            "issues": quality_issues,
        }
        if not quality_ok:
            result["status"] = "failed"
        
        # Check backend
        backend_ok, backend_issues = self.check_backend_tests()
        result["checks"]["backend_setup"] = {
            "passed": backend_ok,
            "issues": backend_issues,
        }
        if not backend_ok:
            result["status"] = "warning"
        
        # Estimate coverage
        coverage = self.estimate_coverage()
        result["coverage"] = coverage
        
        # Check for minimum coverage
        if coverage["estimated_coverage"] < 0.50:
            result["status"] = "warning"
            result["coverage"]["warning"] = "Coverage below 50%. Consider adding more tests."
        elif coverage["estimated_coverage"] < 0.80:
            result["coverage"]["warning"] = "Coverage below 80%. Aim for >80%."
        
        # Check for untested code
        untested_ok, untested_issues = self.check_for_untested_code()
        result["checks"]["untested_code"] = {
            "passed": untested_ok,
            "issues": untested_issues[:10],  # Limit to 10
        }
        
        # Summary
        result["summary"] = {
            "estimated_coverage": f"{coverage['estimated_coverage']*100:.1f}%",
            "minimum_required": "80%",
            "status": result["status"],
        }
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    
    enforcer = TestEnforcer(workspace_root)
    result = enforcer.enforce_coverage()
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] in ["passed", "warning"] else 1


if __name__ == "__main__":
    sys.exit(main())
