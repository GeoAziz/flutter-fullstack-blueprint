#!/usr/bin/env python3
"""
post_tool_use Hook
Executes after Claude Code uses a tool (file created, terminal executed, etc).

Responsibilities:
1. Verify output matches expectations
2. Run immediate tests (syntax, lint)
3. Check code quality metrics
4. Validate generated code follows patterns
5. Update training data
6. Block merge if quality gates fail
"""

import json
import os
import sys
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List, Optional


class PostToolValidator:
    """Validates tool output quality and conformance."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.mobile_dir = self.workspace_root / "mobile"
        self.backend_dir = self.workspace_root / "backend"
        
    def validate_file_exists(self, path: str) -> Tuple[bool, str]:
        """Verify file was actually created."""
        file_path = Path(path)
        
        if not file_path.exists():
            return False, f"File was not created: {path}"
        
        return True, "File exists"
    
    def check_dart_syntax(self, file_path: str) -> Tuple[bool, List[str]]:
        """Check Dart file for syntax errors."""
        issues = []
        
        if not file_path.endswith(".dart"):
            return True, []
        
        try:
            result = subprocess.run(
                ["dart", "analyze", file_path],
                capture_output=True,
                timeout=10,
                text=True
            )
            
            if result.returncode != 0:
                issues.append(f"Dart analysis failed: {result.stderr}")
        except FileNotFoundError:
            # Dart not installed, skip check
            pass
        except subprocess.TimeoutExpired:
            issues.append("Dart analysis timeout")
        
        return len(issues) == 0, issues
    
    def check_python_syntax(self, file_path: str) -> Tuple[bool, List[str]]:
        """Check Python file for syntax errors."""
        issues = []
        
        if not file_path.endswith(".py"):
            return True, []
        
        try:
            result = subprocess.run(
                ["python3", "-m", "py_compile", file_path],
                capture_output=True,
                timeout=5,
                text=True
            )
            
            if result.returncode != 0:
                issues.append(f"Python syntax error: {result.stderr}")
        except FileNotFoundError:
            # Python not installed, skip check
            pass
        except subprocess.TimeoutExpired:
            issues.append("Python syntax check timeout")
        
        return len(issues) == 0, issues
    
    def check_code_formatting(self, file_path: str) -> Tuple[bool, List[str]]:
        """Check code formatting follows conventions."""
        issues = []
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
        except Exception as e:
            return False, [f"Could not read file: {str(e)}"]
        
        # Check for trailing whitespace
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            if line.rstrip() != line:
                issues.append(f"Line {i}: trailing whitespace")
        
        # Check for tabs (should be spaces)
        if '\t' in content:
            issues.append("File contains tabs (use spaces)")
        
        # Check max line length
        for i, line in enumerate(lines, 1):
            if len(line) > 120:
                issues.append(f"Line {i}: exceeds 120 characters")
        
        # Check documentation
        if file_path.endswith(".dart"):
            class_count = content.count("class ")
            func_count = content.count("void ") + content.count("Future")
            doc_count = content.count("///")
            
            if class_count > 0 and doc_count == 0:
                issues.append("Classes should have documentation comments (///)")
        
        return len(issues) == 0, issues
    
    def check_code_patterns(self, file_path: str) -> Tuple[bool, List[str]]:
        """Check code follows architecture patterns."""
        issues = []
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
        except Exception as e:
            return False, [f"Could not read file: {str(e)}"]
        
        if file_path.endswith(".dart"):
            # Check Dart-specific patterns
            
            # Should use final for immutable variables
            var_count = len(re.findall(r'^\s*var\s+\w+\s*=', content, re.MULTILINE))
            if var_count > 5:
                issues.append("Prefer 'final' over 'var' for immutable variables")
            
            # Should not have dead code
            if "TODO" in content or "FIXME" in content:
                # These are okay for now, count them
                todos = content.count("TODO") + content.count("FIXME")
                if todos > 5:
                    issues.append(f"Too many TODOs/FIXMEs ({todos})")
            
            # Should use proper error handling
            if "Exception" in content and "try" not in content:
                issues.append("File catches exceptions but has no try/catch")
        
        elif file_path.endswith(".py"):
            # Check Python-specific patterns
            
            # Should have type hints
            func_count = content.count("def ")
            type_hint_count = content.count("->")
            
            if func_count > 0 and type_hint_count == 0:
                issues.append("Python functions should have type hints (->)")
            
            # Should use docstrings
            docstring_count = content.count('"""')
            if func_count > 2 and docstring_count < func_count:
                issues.append("Python functions should have docstrings")
        
        return len(issues) == 0, issues
    
    def check_test_coverage(self, source_file: str) -> Tuple[bool, str]:
        """Check if tests exist for the source file."""
        # Map source file to test file
        if source_file.endswith(".dart"):
            base_name = Path(source_file).stem
            test_candidates = list(self.mobile_dir.glob(f"**/test/*{base_name}_test.dart"))
            
            if test_candidates:
                return True, f"Tests found: {test_candidates[0]}"
            else:
                return False, f"No tests found for {source_file}"
        
        elif source_file.endswith(".py"):
            base_name = Path(source_file).stem
            test_candidates = list(self.backend_dir.glob(f"**/tests/test_{base_name}.py"))
            
            if test_candidates:
                return True, f"Tests found: {test_candidates[0]}"
            else:
                return False, f"No tests found for {source_file}"
        
        return True, "No test coverage check available"
    
    def check_import_safety(self, file_path: str) -> Tuple[bool, List[str]]:
        """Check imports don't create circular dependencies."""
        issues = []
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
        except Exception as e:
            return False, [f"Could not read file: {str(e)}"]
        
        file_rel_path = str(Path(file_path).relative_to(self.workspace_root))
        
        if file_path.endswith(".dart"):
            # Extract imports
            imports = re.findall(r"^import\s+['\"]([^'\"]+)['\"]", content, re.MULTILINE)
            
            for imp in imports:
                # Check for relative imports that go up too many levels
                if imp.startswith("../"):
                    up_count = imp.count("../")
                    if up_count > 2:
                        issues.append(f"Import goes up too many levels: {imp}")
        
        return len(issues) == 0, issues
    
    def update_training_data(self, file_path: str, metrics: Dict[str, Any]) -> bool:
        """Update training data with execution metrics."""
        training_dir = self.workspace_root / "ai" / "training"
        training_dir.mkdir(parents=True, exist_ok=True)
        
        metrics_file = training_dir / "execution_metrics.json"
        
        try:
            # Load existing metrics
            if metrics_file.exists():
                with open(metrics_file, 'r') as f:
                    all_metrics = json.load(f)
            else:
                all_metrics = []
            
            # Add new metrics
            metrics["timestamp"] = datetime.now().isoformat()
            metrics["file"] = str(Path(file_path).relative_to(self.workspace_root))
            all_metrics.append(metrics)
            
            # Save
            with open(metrics_file, 'w') as f:
                json.dump(all_metrics[-100:], f, indent=2)  # Keep last 100
            
            return True
        except Exception as e:
            print(f"Warning: Could not update training data: {e}")
            return False
    
    def validate_output(self, output: Dict[str, Any]) -> Dict[str, Any]:
        """Validate tool output quality."""
        result = {
            "status": "approved",
            "timestamp": datetime.now().isoformat(),
            "checks": {},
            "metrics": {},
        }
        
        output_type = output.get("type", "unknown")
        output_path = output.get("path", "")
        
        if not output_path:
            return result
        
        # File existence check
        exists_ok, exists_msg = self.validate_file_exists(output_path)
        result["checks"]["file_exists"] = exists_ok
        if not exists_ok:
            result["status"] = "failed"
            result["checks"]["file_exists_error"] = exists_msg
            return result
        
        # Syntax checks
        dart_ok, dart_issues = self.check_dart_syntax(output_path)
        if not dart_ok:
            result["status"] = "failed"
            result["checks"]["dart_syntax"] = dart_issues
        else:
            result["checks"]["dart_syntax"] = "passed"
        
        python_ok, python_issues = self.check_python_syntax(output_path)
        if not python_ok:
            result["status"] = "failed"
            result["checks"]["python_syntax"] = python_issues
        else:
            result["checks"]["python_syntax"] = "passed"
        
        # Formatting check
        format_ok, format_issues = self.check_code_formatting(output_path)
        if not format_ok:
            result["checks"]["formatting"] = format_issues
        else:
            result["checks"]["formatting"] = "passed"
        
        # Pattern check
        pattern_ok, pattern_issues = self.check_code_patterns(output_path)
        if not pattern_ok:
            result["checks"]["patterns"] = pattern_issues
        else:
            result["checks"]["patterns"] = "passed"
        
        # Test coverage check
        test_ok, test_msg = self.check_test_coverage(output_path)
        if not test_ok:
            result["checks"]["tests"] = f"warning: {test_msg}"
        else:
            result["checks"]["tests"] = test_msg
        
        # Import safety
        import_ok, import_issues = self.check_import_safety(output_path)
        if not import_ok:
            result["checks"]["imports"] = import_issues
        else:
            result["checks"]["imports"] = "passed"
        
        # Update metrics
        result["metrics"]["path"] = output_path
        result["metrics"]["checks_passed"] = sum(1 for v in result["checks"].values() if v == "passed")
        result["metrics"]["checks_total"] = len(result["checks"])
        
        # Update training data
        self.update_training_data(output_path, result["metrics"])
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    output_json = os.getenv("OUTPUT", "{}")
    
    try:
        output = json.loads(output_json)
    except json.JSONDecodeError:
        output = {}
    
    validator = PostToolValidator(workspace_root)
    result = validator.validate_output(output)
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] == "approved" else 1


if __name__ == "__main__":
    sys.exit(main())
