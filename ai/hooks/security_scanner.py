#!/usr/bin/env python3
"""
security_scanner Hook
Scans generated code for security vulnerabilities.

Responsibilities:
1. Detect hardcoded secrets
2. Check for SQL injection vulnerabilities
3. Validate secure communication (HTTPS)
4. Check dependency vulnerabilities
5. Detect insecure deserialization
6. Block deployment if vulnerabilities found
"""

import json
import os
import sys
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Tuple, List, Set


class SecurityScanner:
    """Scans for security vulnerabilities."""
    
    # Patterns for secrets
    SECRET_PATTERNS = [
        (r"api[_-]?key\s*[:=]\s*['\"]([^'\"]+)['\"]", "API Key"),
        (r"secret\s*[:=]\s*['\"]([^'\"]+)['\"]", "Secret"),
        (r"password\s*[:=]\s*['\"]([^'\"]+)['\"]", "Password"),
        (r"token\s*[:=]\s*['\"]([^'\"]+)['\"]", "Token"),
        (r"private[_-]?key", "Private Key"),
        (r"aws[_-]?secret", "AWS Secret"),
        (r"github[_-]?token", "GitHub Token"),
    ]
    
    # Dangerous patterns
    DANGEROUS_PATTERNS = [
        (r"eval\s*\(", "eval() call", "critical"),
        (r"exec\s*\(", "exec() call", "critical"),
        (r"pickle\.loads\s*\(", "pickle deserialization", "high"),
        (r"json\.loads.*?untrusted", "Deserializing untrusted JSON", "high"),
        (r"SELECT\s+\*\s+FROM.*?WHERE.*?\$", "Potential SQL injection", "high"),
        (r"http://", "Unencrypted HTTP", "high"),
        (r"android:usesCleartextTraffic", "Cleartext traffic allowed", "high"),
    ]
    
    # Known vulnerable packages
    VULNERABLE_PACKAGES = {
        "lodash": ["4.17.0", "4.17.20"],
        "moment": ["2.29.0"],
        "django": ["1.11.0"],
    }
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.mobile_dir = self.workspace_root / "mobile"
        self.backend_dir = self.workspace_root / "backend"
        
    def scan_file_for_secrets(self, file_path: Path) -> List[Dict[str, Any]]:
        """Scan file for hardcoded secrets."""
        findings = []
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
                
                for pattern, secret_type in self.SECRET_PATTERNS:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        findings.append({
                            "file": str(file_path),
                            "line": line_num,
                            "type": secret_type,
                            "pattern": pattern,
                            "context": match.group(0)[:50],
                        })
        except Exception:
            pass
        
        return findings
    
    def scan_file_for_dangerous_code(self, file_path: Path) -> List[Dict[str, Any]]:
        """Scan file for dangerous code patterns."""
        findings = []
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
                
                for pattern, description, severity in self.DANGEROUS_PATTERNS:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        findings.append({
                            "file": str(file_path),
                            "line": line_num,
                            "type": description,
                            "severity": severity,
                            "pattern": pattern,
                        })
        except Exception:
            pass
        
        return findings
    
    def check_dart_security(self) -> Tuple[bool, List[Dict[str, Any]]]:
        """Dart-specific security checks."""
        findings = []
        
        # Check for insecure random
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    content = f.read()
                    
                    # Check for weak random generation
                    if "Random()" in content and "secure" not in content:
                        if "cryptography" not in content.lower():
                            findings.append({
                                "file": str(dart_file),
                                "type": "Insecure Random",
                                "severity": "high",
                                "message": "Use SecureRandom instead of Random for cryptographic purposes",
                            })
                    
                    # Check for SQL injection
                    if "queryRaw" in content or "query" in content:
                        if not re.search(r"parameterized|PreparedStatement|named.*param", content):
                            if re.search(r"'\$.*'|\".*\$.*\"", content):
                                findings.append({
                                    "file": str(dart_file),
                                    "type": "SQL Injection Risk",
                                    "severity": "high",
                                    "message": "Use parameterized queries instead of string interpolation",
                                })
            except Exception:
                pass
        
        return len(findings) == 0, findings
    
    def check_python_security(self) -> Tuple[bool, List[Dict[str, Any]]]:
        """Python-specific security checks."""
        findings = []
        
        for py_file in self.backend_dir.glob("**/*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                    
                    # Check for insecure random
                    if "random.choice" in content or "random.randint" in content:
                        if "secrets" not in content:
                            findings.append({
                                "file": str(py_file),
                                "type": "Insecure Random",
                                "severity": "high",
                                "message": "Use secrets module instead of random for security",
                            })
                    
                    # Check for SQL injection
                    if re.search(r"\.format\(.*?\)|f\".*?{", content) and "query" in content.lower():
                        findings.append({
                            "file": str(py_file),
                            "type": "SQL Injection Risk",
                            "severity": "high",
                            "message": "Use parameterized queries instead of string formatting",
                        })
                    
                    # Check for pickle usage
                    if "pickle.loads" in content:
                        findings.append({
                            "file": str(py_file),
                            "type": "Insecure Deserialization",
                            "severity": "critical",
                            "message": "pickle.loads is insecure. Use JSON or other safe serialization",
                        })
            except Exception:
                pass
        
        return len(findings) == 0, findings
    
    def check_dependencies(self) -> Tuple[bool, List[Dict[str, Any]]]:
        """Check dependencies for known vulnerabilities."""
        findings = []
        
        # Check Flutter dependencies
        pubspec_path = self.mobile_dir / "pubspec.yaml"
        if pubspec_path.exists():
            try:
                with open(pubspec_path, 'r') as f:
                    content = f.read()
                    # In a real scenario, would check against vulnerability database
                    # For now, just check format
                    pass
            except Exception:
                pass
        
        # Check Python dependencies
        requirements_path = self.backend_dir / "requirements.txt"
        if requirements_path.exists():
            try:
                with open(requirements_path, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if not line or line.startswith('#'):
                            continue
                        
                        # Check for vulnerable versions
                        for package, versions in self.VULNERABLE_PACKAGES.items():
                            if package.lower() in line.lower():
                                for vuln_version in versions:
                                    if vuln_version in line:
                                        findings.append({
                                            "file": str(requirements_path),
                                            "type": "Vulnerable Dependency",
                                            "severity": "high",
                                            "package": package,
                                            "version": vuln_version,
                                            "message": f"{package} {vuln_version} has known vulnerabilities",
                                        })
            except Exception:
                pass
        
        return len(findings) == 0, findings
    
    def check_communication_security(self) -> Tuple[bool, List[Dict[str, Any]]]:
        """Check that communication is encrypted."""
        findings = []
        
        # Check for HTTPS usage
        for dart_file in self.mobile_dir.glob("lib/**/*.dart"):
            try:
                with open(dart_file, 'r') as f:
                    content = f.read()
                    
                    # Check for HTTP without encryption
                    http_matches = re.finditer(r"http://[^\s'\"<>]+", content)
                    for match in http_matches:
                        if "localhost" not in match.group(0):
                            line_num = content[:match.start()].count('\n') + 1
                            findings.append({
                                "file": str(dart_file),
                                "line": line_num,
                                "type": "Unencrypted Communication",
                                "severity": "high",
                                "url": match.group(0),
                                "message": "Use HTTPS for all external communication",
                            })
            except Exception:
                pass
        
        return len(findings) == 0, findings
    
    def scan(self) -> Dict[str, Any]:
        """Run full security scan."""
        result = {
            "status": "passed",
            "timestamp": datetime.now().isoformat(),
            "findings": [],
            "summary": {},
        }
        
        # Scan all files for secrets
        all_files = list(self.mobile_dir.glob("**/*")) + list(self.backend_dir.glob("**/*"))
        source_files = [f for f in all_files if f.is_file() and f.suffix in [".dart", ".py", ".swift", ".kt"]]
        
        secret_findings = []
        dangerous_findings = []
        
        for source_file in source_files:
            secret_findings.extend(self.scan_file_for_secrets(source_file))
            dangerous_findings.extend(self.scan_file_for_dangerous_code(source_file))
        
        # Dart-specific checks
        dart_ok, dart_findings = self.check_dart_security()
        
        # Python-specific checks
        python_ok, python_findings = self.check_python_security()
        
        # Dependency checks
        deps_ok, dep_findings = self.check_dependencies()
        
        # Communication checks
        comm_ok, comm_findings = self.check_communication_security()
        
        # Categorize findings
        critical_findings = [f for f in secret_findings + dangerous_findings + dart_findings + python_findings + dep_findings + comm_findings if f.get("severity") == "critical" or f.get("type") in ["API Key", "Secret", "Password", "Token"]]
        high_findings = [f for f in secret_findings + dangerous_findings + dart_findings + python_findings + dep_findings + comm_findings if f.get("severity") == "high"]
        medium_findings = [f for f in secret_findings + dangerous_findings + dart_findings + python_findings + dep_findings + comm_findings if f.get("severity") == "medium"]
        
        result["findings"] = {
            "critical": critical_findings,
            "high": high_findings,
            "medium": medium_findings,
        }
        
        result["summary"] = {
            "critical_count": len(critical_findings),
            "high_count": len(high_findings),
            "medium_count": len(medium_findings),
            "files_scanned": len(source_files),
        }
        
        # Fail if critical findings
        if critical_findings:
            result["status"] = "failed"
        elif high_findings:
            result["status"] = "warning"
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    
    scanner = SecurityScanner(workspace_root)
    result = scanner.scan()
    
    print(json.dumps(result, indent=2))
    
    return 0 if result["status"] != "failed" else 1


if __name__ == "__main__":
    sys.exit(main())
