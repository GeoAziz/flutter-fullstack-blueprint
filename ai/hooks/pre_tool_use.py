#!/usr/bin/env python3
"""
pre_tool_use Hook
Executes before Claude Code uses ANY tool (create_file, edit file, run_terminal, etc).

Responsibilities:
1. Block dangerous operations (deleting product/, etc)
2. Validate file paths are in allowed directories
3. Check for hardcoded secrets/credentials
4. Prevent direct modifications to product/ folder
5. Ensure git operations are safe
6. Rate limit tool usage
"""

import json
import os
import sys
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List


class ToolUseValidator:
    """Validates tool operations before execution."""
    
    # Protected directories that should never be deleted/modified
    PROTECTED_DIRS = {
        "product/": "Product requirements are human-only",
        "ai/policies.md": "AI policies are system constraints",
    }
    
    # Allowed base directories for creation
    ALLOWED_DIRS = [
        "mobile/",
        "backend/",
        "infra/",
        "ai/hooks/",
        "ai/agents/",
        "ai/prompts/",
        "ai/patterns/",
        "ai/training/",
    ]
    
    # Secret patterns to detect
    SECRET_PATTERNS = [
        r"api[_-]?key\s*[:=]",
        r"secret\s*[:=]",
        r"password\s*[:=]",
        r"token\s*[:=]",
        r"credential\s*[:=]",
        r"private[_-]?key",
        r"aws[_-]?secret",
        r"github[_-]?token",
    ]
    
    # Dangerous terminal commands
    DANGEROUS_COMMANDS = [
        "rm -rf /",
        "sudo rm",
        "rm -rf product/",
        "mv product/",
        "git push --force-with-lease",
        "> /dev/null 2>&1",  # Command suppression
    ]
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.operation_count = 0
        self.max_operations_per_request = 50
    
    def check_file_path(self, path: str) -> Tuple[bool, str]:
        """Validate file path is in allowed location."""
        file_path = Path(path)
        
        # Check if path is absolute and within workspace
        try:
            file_path.relative_to(self.workspace_root)
        except ValueError:
            return False, f"Path {path} is outside workspace"
        
        # Check against protected directories
        for protected_dir, reason in self.PROTECTED_DIRS.items():
            if protected_dir in str(path):
                return False, f"Cannot modify {protected_dir}: {reason}"
        
        return True, "Path is valid"
    
    def check_file_content(self, content: str) -> Tuple[bool, List[str]]:
        """Check file content for secrets and violations."""
        issues = []
        
        # Check for hardcoded secrets
        for pattern in self.SECRET_PATTERNS:
            if re.search(pattern, content, re.IGNORECASE):
                issues.append(f"Potential hardcoded secret detected: {pattern}")
        
        # Check for common secret values
        secret_values = [
            r"sk-[a-zA-Z0-9]{40,}",  # OpenAI API keys
            r"AKIA[0-9A-Z]{16}",  # AWS access keys
            r"ghp_[a-zA-Z0-9]{36}",  # GitHub tokens
        ]
        
        for secret_pattern in secret_values:
            if re.search(secret_pattern, content):
                issues.append("Potential API key/token detected in content")
                break
        
        return len(issues) == 0, issues
    
    def check_terminal_command(self, command: str) -> Tuple[bool, str]:
        """Validate terminal commands are safe."""
        # Check against dangerous patterns
        for dangerous in self.DANGEROUS_COMMANDS:
            if dangerous.lower() in command.lower():
                return False, f"Dangerous command blocked: {dangerous}"
        
        # Check for command chaining that suppresses output
        if "2>&1" in command and "tee" not in command:
            return False, "Output suppression not allowed (use tee for logging)"
        
        # Check for production deployments without confirmation
        if any(prod_term in command.lower() for prod_term in ["deploy", "production", "prod.env"]):
            return False, "Production operations require explicit human confirmation"
        
        return True, "Command is safe"
    
    def check_git_operation(self, command: str) -> Tuple[bool, str]:
        """Validate git operations."""
        if "git" not in command:
            return True, "Not a git operation"
        
        dangerous_git = [
            "force-with-lease",
            "--force",
            "history rewrite",
            "git push main",  # Should be PR-based
            "git push master",
        ]
        
        for dangerous in dangerous_git:
            if dangerous in command.lower():
                return False, f"Dangerous git operation blocked: {dangerous}"
        
        if "git push" in command and "origin" in command and "main" not in command:
            # Allow pushes to feature branches
            return True, "Git operation is safe"
        
        return True, "Git operation is safe"
    
    def check_deletion(self, path: str) -> Tuple[bool, str]:
        """Validate deletions are safe."""
        # Deletions of important files/folders
        dangerous_paths = [
            "product/",
            "ai/policies.md",
            "README.md",
            "mobile/lib/",
            "backend/api/",
        ]
        
        for dangerous in dangerous_paths:
            if dangerous in path:
                return False, f"Deletion of {dangerous} is not allowed"
        
        return True, "Deletion is safe"
    
    def check_rate_limit(self) -> Tuple[bool, str]:
        """Check operation rate limiting."""
        self.operation_count += 1
        
        if self.operation_count > self.max_operations_per_request:
            return False, f"Rate limit exceeded: {self.max_operations_per_request} operations per request"
        
        return True, f"Operation {self.operation_count}/{self.max_operations_per_request}"
    
    def validate_operation(self, operation: Dict[str, Any]) -> Dict[str, Any]:
        """Validate a tool operation."""
        op_type = operation.get("type", "unknown")
        
        result = {
            "status": "approved",
            "operation_type": op_type,
            "timestamp": datetime.now().isoformat(),
            "issues": [],
        }
        
        # Check rate limit first
        rate_ok, rate_msg = self.check_rate_limit()
        if not rate_ok:
            result["status"] = "blocked"
            result["issues"].append(rate_msg)
            return result
        
        # Validate based on operation type
        if op_type == "create_file":
            path = operation.get("path", "")
            content = operation.get("content", "")
            
            # Check path
            path_ok, path_msg = self.check_file_path(path)
            if not path_ok:
                result["status"] = "blocked"
                result["issues"].append(path_msg)
            
            # Check content
            content_ok, content_issues = self.check_file_content(content)
            if not content_ok:
                result["status"] = "blocked"
                result["issues"].extend(content_issues)
        
        elif op_type == "edit_file":
            path = operation.get("path", "")
            old_content = operation.get("old_content", "")
            new_content = operation.get("new_content", "")
            
            # Check path
            path_ok, path_msg = self.check_file_path(path)
            if not path_ok:
                result["status"] = "blocked"
                result["issues"].append(path_msg)
            
            # Check new content
            content_ok, content_issues = self.check_file_content(new_content)
            if not content_ok:
                result["status"] = "blocked"
                result["issues"].extend(content_issues)
        
        elif op_type == "delete_file":
            path = operation.get("path", "")
            
            # Check deletion safety
            delete_ok, delete_msg = self.check_deletion(path)
            if not delete_ok:
                result["status"] = "blocked"
                result["issues"].append(delete_msg)
        
        elif op_type == "run_terminal":
            command = operation.get("command", "")
            
            # Check command safety
            cmd_ok, cmd_msg = self.check_terminal_command(command)
            if not cmd_ok:
                result["status"] = "blocked"
                result["issues"].append(cmd_msg)
            
            # Check git operations
            git_ok, git_msg = self.check_git_operation(command)
            if not git_ok:
                result["status"] = "blocked"
                result["issues"].append(git_msg)
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    operation_json = os.getenv("OPERATION", "{}")
    
    try:
        operation = json.loads(operation_json)
    except json.JSONDecodeError:
        operation = {}
    
    validator = ToolUseValidator(workspace_root)
    result = validator.validate_operation(operation)
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] == "approved" else 1


if __name__ == "__main__":
    sys.exit(main())
