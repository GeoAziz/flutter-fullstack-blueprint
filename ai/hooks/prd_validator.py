#!/usr/bin/env python3
"""
prd_validator Hook
Validates Product Requirements Document completeness before processing.

Responsibilities:
1. Check all required PRD sections exist
2. Validate feature definitions (P0/P1/P2, acceptance criteria)
3. Validate metrics are measurable (not vague)
4. Check user flows are defined for critical features
5. Ensure non-goals are explicit
6. Block PRDs that are incomplete or vague
"""

import json
import os
import sys
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Any


class PRDValidator:
    """Validates Product Requirements Document completeness."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.product_dir = self.workspace_root / "product"
        self.prd_path = self.product_dir / "prd.md"
        
    def load_prd(self) -> str:
        """Load PRD content."""
        if not self.prd_path.exists():
            raise FileNotFoundError(f"PRD not found at {self.prd_path}")
        
        with open(self.prd_path, 'r') as f:
            return f.read()
    
    def extract_section(self, content: str, section_name: str) -> str:
        """Extract a section from PRD."""
        # Match section headers (##, ###, etc)
        pattern = rf"#+\s+{re.escape(section_name)}.*?\n(.*?)(?=\n#+\s|\Z)"
        match = re.search(pattern, content, re.IGNORECASE | re.DOTALL)
        return match.group(1).strip() if match else ""
    
    def check_required_sections(self, content: str) -> Tuple[bool, List[str]]:
        """Check that all required sections exist."""
        required_sections = [
            "Problem Statement",
            "User Personas",
            "Success Metrics",
            "Core Features",
            "Constraints",
            "Non-Goals",
            "User Flows",
            "Design Requirements",
            "Execution Metrics"
        ]
        
        missing = []
        for section in required_sections:
            if self.extract_section(content, section) == "":
                missing.append(section)
        
        return len(missing) == 0, missing
    
    def check_problem_statement(self, content: str) -> Tuple[bool, List[str]]:
        """Validate problem statement."""
        issues = []
        problem = self.extract_section(content, "Problem Statement")
        
        if len(problem) < 100:
            issues.append("Problem statement too brief (< 100 characters)")
        
        if "user" not in problem.lower() and "developer" not in problem.lower():
            issues.append("Problem statement doesn't mention the user")
        
        return len(issues) == 0, issues
    
    def check_personas(self, content: str) -> Tuple[bool, List[str]]:
        """Validate user personas."""
        issues = []
        personas = self.extract_section(content, "User Personas")
        
        # Count personas (look for persona headers)
        persona_count = len(re.findall(r"###\s+\w+", personas))
        
        if persona_count < 1:
            issues.append("At least 1 user persona required")
        
        required_persona_fields = ["Goal", "Pain Point", "Skill Level"]
        for field in required_persona_fields:
            if field.lower() not in personas.lower():
                issues.append(f"Persona missing '{field}' details")
        
        return len(issues) == 0, issues
    
    def check_metrics(self, content: str) -> Tuple[bool, List[str]]:
        """Validate success metrics are measurable."""
        issues = []
        metrics = self.extract_section(content, "Success Metrics")
        
        # Check for specific numbers (not vague language)
        vague_terms = ["good", "better", "fast", "smooth", "nice", "easy"]
        metric_lines = metrics.split('\n')
        
        for line in metric_lines:
            if any(term in line.lower() for term in vague_terms):
                if not re.search(r'\d+', line):  # No numbers in the metric
                    issues.append(f"Vague metric: {line.strip()}")
        
        # Check for actual metrics
        has_numbers = bool(re.search(r'\d+', metrics))
        if not has_numbers:
            issues.append("Metrics must include specific numbers/percentages")
        
        metric_count = len([l for l in metric_lines if l.strip() and not l.startswith('#')])
        if metric_count < 2:
            issues.append("At least 2 measurable metrics required")
        
        return len(issues) == 0, issues
    
    def check_features(self, content: str) -> Tuple[bool, List[str]]:
        """Validate feature definitions."""
        issues = []
        features_section = self.extract_section(content, "Core Features")
        
        # Check for priority levels
        has_p0 = "P0" in features_section or "P0:" in features_section
        has_p1 = "P1" in features_section or "P1:" in features_section
        
        if not has_p0:
            issues.append("Features must have P0 (MVP) definitions")
        
        # Check for acceptance criteria
        feature_count = len(re.findall(r"###\s+\w+", features_section))
        acceptance_count = len(re.findall(r"Acceptance Criteria|acceptance criteria", features_section, re.IGNORECASE))
        
        if feature_count > 0 and acceptance_count < 1:
            issues.append("Features must include acceptance criteria")
        
        if feature_count < 1:
            issues.append("At least 1 core feature required")
        
        return len(issues) == 0, issues
    
    def check_non_goals(self, content: str) -> Tuple[bool, List[str]]:
        """Validate non-goals are explicit."""
        issues = []
        non_goals = self.extract_section(content, "Non-Goals")
        
        if len(non_goals) < 50:
            issues.append("Non-goals section too brief (must be explicit about exclusions)")
        
        # Check that non-goals have rationale
        has_rationale = "reason" in non_goals.lower() or "why" in non_goals.lower()
        if not has_rationale:
            issues.append("Non-goals should include rationale for exclusions")
        
        return len(issues) == 0, issues
    
    def check_user_flows(self, content: str) -> Tuple[bool, List[str]]:
        """Validate user flows are referenced."""
        issues = []
        flows = self.extract_section(content, "User Flows")
        
        if len(flows) < 20:
            issues.append("User flows section should reference user_flows.md")
        
        # Check if user_flows.md is referenced
        flows_path = self.product_dir / "user_flows.md"
        if not flows_path.exists():
            issues.append("user_flows.md must exist and be referenced in PRD")
        
        return len(issues) == 0, issues
    
    def check_constraints(self, content: str) -> Tuple[bool, List[str]]:
        """Validate constraints reference."""
        issues = []
        constraints = self.extract_section(content, "Constraints")
        
        if len(constraints) < 20:
            issues.append("Constraints section should reference constraints.md")
        
        # Check if constraints.md exists
        constraints_path = self.product_dir / "constraints.md"
        if not constraints_path.exists():
            issues.append("constraints.md must exist and be referenced in PRD")
        
        return len(issues) == 0, issues
    
    def validate(self) -> Dict[str, Any]:
        """Run full PRD validation."""
        try:
            content = self.load_prd()
        except FileNotFoundError as e:
            return {
                "status": "error",
                "message": str(e),
                "timestamp": datetime.now().isoformat()
            }
        
        validations = [
            ("Required Sections", self.check_required_sections(content)),
            ("Problem Statement", self.check_problem_statement(content)),
            ("User Personas", self.check_personas(content)),
            ("Success Metrics", self.check_metrics(content)),
            ("Core Features", self.check_features(content)),
            ("Non-Goals", self.check_non_goals(content)),
            ("User Flows", self.check_user_flows(content)),
            ("Constraints", self.check_constraints(content)),
        ]
        
        all_valid = True
        issues = {}
        
        for check_name, (is_valid, check_issues) in validations:
            if not is_valid:
                all_valid = False
                issues[check_name] = check_issues
        
        result = {
            "status": "approved" if all_valid else "rejected",
            "timestamp": datetime.now().isoformat(),
            "prd_path": str(self.prd_path),
            "is_valid": all_valid,
            "checks_passed": len([v for v in validations if v[1][0]]),
            "checks_total": len(validations),
        }
        
        if not all_valid:
            result["issues"] = issues
        
        return result


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    
    validator = PRDValidator(workspace_root)
    result = validator.validate()
    
    print(json.dumps(result, indent=2))
    
    # Exit with non-zero if validation failed
    return 0 if result["status"] == "approved" else 1


if __name__ == "__main__":
    sys.exit(main())
