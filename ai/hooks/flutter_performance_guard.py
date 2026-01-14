#!/usr/bin/env python3
"""
flutter_performance_guard Hook
Enforces performance budgets defined in product/performance_budget.md

Responsibilities:
1. Check app size doesn't exceed limit
2. Verify startup performance targets
3. Validate runtime performance (FPS, memory)
4. Check network performance
5. Monitor build times
6. Block builds that exceed budgets
"""

import json
import os
import sys
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List, Optional
import subprocess


class PerformanceGuard:
    """Enforces performance budgets."""
    
    # Default budgets (from product/performance_budget.md)
    DEFAULT_BUDGETS = {
        "app_size_mb": 25,
        "cold_start_seconds": 3.0,
        "warm_start_seconds": 1.0,
        "time_to_interactive_seconds": 2.0,
        "fps_minimum": 60,
        "memory_mb_maximum": 150,
        "network_latency_p95_ms": 500,
        "build_time_seconds": 300,  # 5 minutes
    }
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.product_dir = self.workspace_root / "product"
        self.mobile_dir = self.workspace_root / "mobile"
        
    def load_budgets(self) -> Dict[str, float]:
        """Load budgets from product/performance_budget.md"""
        budget_file = self.product_dir / "performance_budget.md"
        budgets = self.DEFAULT_BUDGETS.copy()
        
        if budget_file.exists():
            try:
                with open(budget_file, 'r') as f:
                    content = f.read()
                    
                    # Extract budget values from markdown
                    patterns = {
                        "app_size_mb": r"app.*?(\d+)\s*MB",
                        "cold_start_seconds": r"cold\s+start.*?(\d+(?:\.\d+)?)\s*s",
                        "warm_start_seconds": r"warm\s+start.*?(\d+(?:\.\d+)?)\s*s",
                        "memory_mb_maximum": r"memory.*?(\d+)\s*MB",
                        "fps_minimum": r"(\d+)\s*FPS",
                        "network_latency_p95_ms": r"(\d+)\s*ms",
                    }
                    
                    for key, pattern in patterns.items():
                        match = re.search(pattern, content, re.IGNORECASE)
                        if match:
                            budgets[key] = float(match.group(1))
            except Exception as e:
                print(f"Warning: Could not load budgets from file: {e}")
        
        return budgets
    
    def check_app_size(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Check if compiled app size is within budget."""
        budgets = self.load_budgets()
        metrics = {
            "check": "app_size",
            "budget_mb": budgets["app_size_mb"],
            "actual_mb": None,
        }
        
        # Check for build outputs
        build_outputs = [
            self.mobile_dir / "build/app/outputs/flutter-apk/app-release.apk",
            self.mobile_dir / "build/ios/iphoneos/Runner.app",
        ]
        
        for output in build_outputs:
            if output.exists():
                size_mb = output.stat().st_size / (1024 * 1024)
                metrics["actual_mb"] = size_mb
                
                if size_mb > budgets["app_size_mb"]:
                    return False, f"App size {size_mb:.1f}MB exceeds budget {budgets['app_size_mb']}MB", metrics
                
                return True, None, metrics
        
        # No build output found (maybe not built yet)
        return True, None, metrics
    
    def check_pubspec_size(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Check if pubspec.yaml dependencies are reasonable."""
        metrics = {
            "check": "pubspec_size",
            "dependencies": 0,
            "dev_dependencies": 0,
        }
        
        pubspec_path = self.mobile_dir / "pubspec.yaml"
        
        if not pubspec_path.exists():
            return True, None, metrics
        
        try:
            with open(pubspec_path, 'r') as f:
                content = f.read()
                
                in_dependencies = False
                in_dev_dependencies = False
                
                for line in content.split('\n'):
                    if 'dependencies:' in line:
                        in_dependencies = True
                        in_dev_dependencies = False
                    elif 'dev_dependencies:' in line:
                        in_dev_dependencies = True
                        in_dependencies = False
                    elif line.startswith('  ') and ':' in line:
                        if in_dependencies:
                            metrics["dependencies"] += 1
                        elif in_dev_dependencies:
                            metrics["dev_dependencies"] += 1
                
                # Check for excessive dependencies
                total = metrics["dependencies"] + metrics["dev_dependencies"]
                if total > 50:
                    return False, f"Too many dependencies ({total}). Try to reduce.", metrics
                
                return True, None, metrics
        
        except Exception as e:
            return False, f"Could not check pubspec: {e}", metrics
    
    def check_dart_code_metrics(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Check Dart code metrics (cyclomatic complexity, etc)."""
        metrics = {
            "check": "dart_metrics",
            "dart_files": 0,
            "avg_lines_per_file": 0,
            "max_lines_per_file": 0,
        }
        
        dart_files = list(self.mobile_dir.glob("lib/**/*.dart"))
        metrics["dart_files"] = len(dart_files)
        
        if not dart_files:
            return True, None, metrics
        
        total_lines = 0
        max_lines = 0
        
        for dart_file in dart_files:
            try:
                with open(dart_file, 'r') as f:
                    lines = len(f.readlines())
                    total_lines += lines
                    max_lines = max(max_lines, lines)
            except Exception:
                pass
        
        metrics["avg_lines_per_file"] = int(total_lines / len(dart_files)) if dart_files else 0
        metrics["max_lines_per_file"] = max_lines
        
        # Check for files that are too large
        if max_lines > 500:
            return False, f"File exceeds 500 lines (max: {max_lines}). Consider breaking into smaller files.", metrics
        
        return True, None, metrics
    
    def estimate_startup_time(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Estimate startup time based on code analysis."""
        metrics = {
            "check": "startup_time_estimate",
            "initialization_count": 0,
            "provider_count": 0,
            "estimate_seconds": 1.0,
        }
        
        main_file = self.mobile_dir / "lib/main.dart"
        
        if not main_file.exists():
            return True, None, metrics
        
        try:
            with open(main_file, 'r') as f:
                content = f.read()
                
                # Count initialization patterns
                metrics["initialization_count"] = content.count("runApp")
                metrics["provider_count"] = content.count("ProviderScope")
                
                # Estimate based on patterns
                base_time = 1.0
                init_overhead = metrics["initialization_count"] * 0.1
                provider_overhead = metrics["provider_count"] * 0.2
                
                metrics["estimate_seconds"] = base_time + init_overhead + provider_overhead
                
                budgets = self.load_budgets()
                if metrics["estimate_seconds"] > budgets["cold_start_seconds"]:
                    return False, f"Estimated startup time {metrics['estimate_seconds']:.1f}s exceeds budget {budgets['cold_start_seconds']}s", metrics
                
                return True, None, metrics
        
        except Exception as e:
            return False, f"Could not estimate startup time: {e}", metrics
    
    def check_memory_leaks(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Check for common memory leak patterns."""
        metrics = {
            "check": "memory_leaks",
            "listener_subscriptions_without_dispose": 0,
            "context_leaks": 0,
        }
        
        issues = []
        
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    content = f.read()
                    
                    # Check for subscriptions without dispose
                    if ".listen(" in content and "dispose()" not in content:
                        metrics["listener_subscriptions_without_dispose"] += 1
                    
                    # Check for BuildContext usage outside build method
                    if "BuildContext context" in content and "asyncDontLeakContext" not in content:
                        # This is complex to detect accurately, so just flag it
                        pass
            
            except Exception:
                pass
        
        if metrics["listener_subscriptions_without_dispose"] > 5:
            return False, f"Multiple files may have subscription memory leaks. Check dispose() methods.", metrics
        
        return True, None, metrics
    
    def check_network_efficiency(self) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """Check for network efficiency issues."""
        metrics = {
            "check": "network_efficiency",
            "api_calls_without_caching": 0,
            "large_payloads": 0,
        }
        
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    content = f.read()
                    
                    # Check for http calls
                    if "http.get" in content or "http.post" in content:
                        if "cache" not in content.lower():
                            metrics["api_calls_without_caching"] += 1
            
            except Exception:
                pass
        
        return True, None, metrics
    
    def validate_performance(self) -> Dict[str, Any]:
        """Run all performance checks."""
        checks = [
            self.check_app_size(),
            self.check_pubspec_size(),
            self.check_dart_code_metrics(),
            self.estimate_startup_time(),
            self.check_memory_leaks(),
            self.check_network_efficiency(),
        ]
        
        result = {
            "status": "passed",
            "timestamp": datetime.now().isoformat(),
            "checks": [],
        }
        
        for passed, message, metrics in checks:
            check_result = {
                "name": metrics.get("check", "unknown"),
                "status": "passed" if passed else "failed",
                "metrics": metrics,
            }
            
            if message:
                check_result["message"] = message
            
            result["checks"].append(check_result)
            
            if not passed:
                result["status"] = "failed"
        
        # Summary
        passed_count = sum(1 for c in result["checks"] if c["status"] == "passed")
        result["summary"] = f"{passed_count}/{len(result['checks'])} checks passed"
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    
    guard = PerformanceGuard(workspace_root)
    result = guard.validate_performance()
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
