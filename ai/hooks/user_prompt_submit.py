#!/usr/bin/env python3
"""
user_prompt_submit Hook
Executes when user submits a request to Claude Code.

Responsibilities:
1. Validate that PRD exists and is complete
2. Inject product context into the prompt
3. Load relevant patterns and previous solutions
4. Set execution constraints (time, token budget)
5. Determine which agents to activate
6. Block requests that lack proper context
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, List


class PromptValidator:
    """Validates user prompts and injects context."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.product_dir = self.workspace_root / "product"
        self.ai_dir = self.workspace_root / "ai"
        
    def validate_prd_exists(self) -> tuple[bool, str]:
        """Check if PRD exists and is valid."""
        prd_path = self.product_dir / "prd.md"
        
        if not prd_path.exists():
            return False, "PRD not found at product/prd.md. Create it first using the template."
        
        with open(prd_path, 'r') as f:
            content = f.read()
            
        # Check for critical sections
        required_sections = [
            "Problem Statement",
            "User Personas",
            "Success Metrics",
            "Core Features",
            "Constraints",
            "Non-Goals"
        ]
        
        missing = [s for s in required_sections if s.lower() not in content.lower()]
        
        if missing:
            return False, f"PRD missing sections: {', '.join(missing)}"
        
        return True, "PRD is valid"
    
    def validate_constraints(self) -> tuple[bool, str]:
        """Validate that constraints.md is defined."""
        constraints_path = self.product_dir / "constraints.md"
        
        if not constraints_path.exists():
            return False, "Constraints not defined at product/constraints.md"
        
        return True, "Constraints are defined"
    
    def validate_request(self, prompt: str) -> tuple[bool, str]:
        """Validate the user's request."""
        if not prompt or len(prompt.strip()) < 10:
            return False, "Request too vague. Provide at least 10 characters of context."
        
        # Check for feature requests
        if any(keyword in prompt.lower() for keyword in ["feature", "build", "add", "implement", "create"]):
            prd_valid, msg = self.validate_prd_exists()
            if not prd_valid:
                return False, f"Cannot build features without PRD. {msg}"
            
            constraints_valid, msg = self.validate_constraints()
            if not constraints_valid:
                return False, f"Cannot build features without constraints. {msg}"
        
        return True, "Request is valid"
    
    def load_product_context(self) -> Dict[str, str]:
        """Load all product documentation as context."""
        context = {}
        
        for md_file in self.product_dir.glob("*.md"):
            try:
                with open(md_file, 'r') as f:
                    context[md_file.stem] = f.read()
            except Exception as e:
                print(f"Warning: Could not load {md_file.name}: {e}")
        
        return context
    
    def load_patterns(self) -> List[str]:
        """Load successful patterns from previous implementations."""
        patterns = []
        patterns_dir = self.ai_dir / "patterns"
        
        if patterns_dir.exists():
            for pattern_file in patterns_dir.glob("*.md"):
                try:
                    with open(pattern_file, 'r') as f:
                        patterns.append(f.read())
                except Exception as e:
                    print(f"Warning: Could not load pattern {pattern_file.name}: {e}")
        
        return patterns
    
    def load_training_data(self) -> Dict[str, Any]:
        """Load training data from previous successful builds."""
        training_dir = self.ai_dir / "training"
        training_data = {}
        
        if training_dir.exists():
            for json_file in training_dir.glob("*.json"):
                try:
                    with open(json_file, 'r') as f:
                        training_data[json_file.stem] = json.load(f)
                except Exception as e:
                    print(f"Warning: Could not load training data {json_file.name}: {e}")
        
        return training_data
    
    def determine_agents(self, prompt: str) -> List[str]:
        """Determine which agents should be activated."""
        agents = []
        prompt_lower = prompt.lower()
        
        if any(word in prompt_lower for word in ["ui", "widget", "screen", "design"]):
            agents.append("flutter_widget_builder")
        
        if any(word in prompt_lower for word in ["state", "provider", "riverpod", "notifier"]):
            agents.append("flutter_architect")
        
        if any(word in prompt_lower for word in ["api", "backend", "database", "service"]):
            agents.append("backend_engineer")
        
        if any(word in prompt_lower for word in ["native", "swift", "kotlin", "ios", "android"]):
            agents.append("platform_channel_engineer")
        
        if any(word in prompt_lower for word in ["test", "unit", "integration", "golden"]):
            agents.append("test_engineer")
        
        # Always include orchestrator
        if "orchestrator" not in agents:
            agents.insert(0, "orchestrator")
        
        return agents
    
    def set_execution_constraints(self) -> Dict[str, Any]:
        """Set resource constraints for execution."""
        return {
            "max_tokens": 32000,  # Token budget per agent
            "max_time_seconds": 300,  # 5 minute timeout
            "max_parallel_agents": 4,  # Run max 4 agents in parallel
            "quality_gate": True,  # Must pass quality gates
            "test_coverage_minimum": 0.80,  # 80% test coverage required
            "performance_check": True,  # Must pass performance budget check
        }
    
    def inject_context(self, prompt: str) -> str:
        """Create an enhanced prompt with injected context."""
        product_context = self.load_product_context()
        patterns = self.load_patterns()
        
        enhanced_prompt = f"""# User Request

{prompt}

# Product Context

## PRD
{product_context.get('prd', 'No PRD found')}

## Constraints
{product_context.get('constraints', 'No constraints found')}

## UI Kit
{product_context.get('ui_kit', 'No UI kit found')}

# Successful Patterns Reference
{chr(10).join(patterns[:3]) if patterns else 'No patterns found'}

# Implementation Guidelines
- Follow all constraints defined in product/constraints.md
- Enforce test coverage minimum of 80%
- Follow architecture defined in ai/policies.md
- Use patterns from ai/patterns/ directory
- Log execution metrics for training data
"""
        return enhanced_prompt


def main():
    """Main hook execution."""
    workspace_root = os.getenv("WORKSPACE_ROOT", "/home/devmahnx/ai-flutter-fullstack-blueprint")
    user_prompt = os.getenv("USER_PROMPT", "")
    
    validator = PromptValidator(workspace_root)
    
    # 1. Validate request
    valid, msg = validator.validate_request(user_prompt)
    if not valid:
        print(json.dumps({
            "status": "blocked",
            "reason": msg,
            "timestamp": datetime.now().isoformat()
        }))
        sys.exit(1)
    
    # 2. Load context
    product_context = validator.load_product_context()
    training_data = validator.load_training_data()
    
    # 3. Determine agents
    agents = validator.determine_agents(user_prompt)
    
    # 4. Set constraints
    constraints = validator.set_execution_constraints()
    
    # 5. Inject context into prompt
    enhanced_prompt = validator.inject_context(user_prompt)
    
    # 6. Output execution plan
    result = {
        "status": "approved",
        "timestamp": datetime.now().isoformat(),
        "enhanced_prompt": enhanced_prompt,
        "agents_to_activate": agents,
        "execution_constraints": constraints,
        "product_context": {k: len(v) for k, v in product_context.items()},
        "training_samples_available": {k: len(v) for k, v in training_data.items()},
    }
    
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
