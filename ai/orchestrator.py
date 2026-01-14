#!/usr/bin/env python3
"""
Orchestrator
============
Reads product requirements and orchestrates AI agent execution.

Responsibility Chain:
1. Read product/* files (PRD, user flows, design spec)
2. Validate completeness (prd_validator hook)
3. Plan work (analyze what agents are needed)
4. Execute agents (spawn agents, collect outputs)
5. Apply quality gates (hooks: security, tests, performance)
6. Report results (summary with status)

The Orchestrator is the spine of the system.
Everything flows through it.
"""

import json
import sys
import subprocess
from pathlib import Path
from typing import Dict, List, Any, Tuple
from datetime import datetime
from dataclasses import dataclass, asdict


@dataclass
class AgentTask:
    """Represents work for an AI agent."""
    agent_name: str  # "flutter_architect", "widget_builder", etc.
    domain: str  # "state_management", "ui_widgets", etc.
    input_files: List[str]  # Files the agent should read
    output_files: List[str]  # Files the agent is expected to generate/modify
    priority: int  # 1 (must run first) to 5 (can run in parallel)
    
    def __str__(self) -> str:
        return f"{self.agent_name} ({self.domain})"


@dataclass
class HookExecution:
    """Result of running a quality gate hook."""
    hook_name: str
    status: str  # "passed", "warning", "blocked"
    timestamp: str
    findings: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class Orchestrator:
    """Orchestrates AI agent execution and quality gate enforcement."""
    
    def __init__(self, workspace_root: str):
        self.workspace_root = Path(workspace_root)
        self.product_dir = self.workspace_root / "product"
        self.ai_dir = self.workspace_root / "ai"
        self.hooks_dir = self.ai_dir / "hooks"
        self.agents_dir = self.ai_dir / "agents"
        self.mobile_dir = self.workspace_root / "mobile"
        
        self.execution_log = []
        self.agent_results = {}
        self.hook_results = []
        
    def validate_workspace(self) -> Tuple[bool, List[str]]:
        """Verify workspace structure is intact."""
        issues = []
        
        # Check required directories
        required = [self.product_dir, self.ai_dir, self.hooks_dir, self.mobile_dir]
        for d in required:
            if not d.exists():
                issues.append(f"Missing directory: {d}")
        
        # Check required product files
        if (self.product_dir / "counter_prd.md").exists():
            self._log(f"✓ Found counter PRD")
        else:
            issues.append("No counter PRD found (expected for counter example)")
        
        # Check hooks exist
        hook_files = list(self.hooks_dir.glob("*.py"))
        if len(hook_files) < 5:
            issues.append(f"Only {len(hook_files)} hooks found, expected 9+")
        else:
            self._log(f"✓ Found {len(hook_files)} hooks")
        
        # Check agents exist
        agent_files = list(self.agents_dir.glob("*.md"))
        if len(agent_files) < 5:
            issues.append(f"Only {len(agent_files)} agent specs found, expected 7+")
        else:
            self._log(f"✓ Found {len(agent_files)} agent specifications")
        
        return len(issues) == 0, issues
    
    def plan_agents(self) -> List[AgentTask]:
        """Determine what agents need to run based on what changed."""
        agents: List[AgentTask] = []
        
        # For counter example, always run these agents
        agents.append(AgentTask(
            agent_name="flutter_architect",
            domain="state_management",
            input_files=["product/counter_prd.md"],
            output_files=["mobile/lib/features/counter/providers/counter_provider.dart"],
            priority=1,
        ))
        
        agents.append(AgentTask(
            agent_name="backend_engineer",
            domain="data_persistence",
            input_files=["product/counter_prd.md"],
            output_files=["mobile/lib/features/counter/data/counter_repository.dart"],
            priority=1,
        ))
        
        agents.append(AgentTask(
            agent_name="widget_builder",
            domain="ui_widgets",
            input_files=["product/counter_prd.md", "product/ui_kit.md"],
            output_files=["mobile/lib/features/counter/presentation/screens/counter_screen.dart"],
            priority=2,
        ))
        
        agents.append(AgentTask(
            agent_name="test_engineer",
            domain="test_coverage",
            input_files=["product/counter_prd.md"],
            output_files=["mobile/test/features/counter/models/counter_model_test.dart"],
            priority=3,
        ))
        
        self._log(f"Planned {len(agents)} agents to run")
        return agents
    
    def simulate_agents(self, agents: List[AgentTask]) -> Dict[str, Any]:
        """Simulate agent execution (in real system, these would be Claude agents)."""
        self._log("=" * 60)
        self._log("AGENT EXECUTION PHASE")
        self._log("=" * 60)
        
        results = {}
        
        for idx, agent in enumerate(agents, 1):
            status = "✓ SIMULATED"
            self._log(f"\n[{idx}/{len(agents)}] {agent}")
            self._log(f"  Domain: {agent.domain}")
            self._log(f"  Priority: {agent.priority}")
            self._log(f"  Inputs: {', '.join(agent.input_files)}")
            self._log(f"  Outputs: {', '.join(agent.output_files)}")
            self._log(f"  Status: {status} (code already exists in codebase)")
            
            # Verify output files exist
            missing = []
            for output in agent.output_files:
                output_path = self.workspace_root / output
                if output_path.exists():
                    self._log(f"    ✓ {output}")
                else:
                    self._log(f"    ✗ {output} (MISSING)")
                    missing.append(output)
            
            results[agent.agent_name] = {
                "status": "success" if not missing else "partial",
                "files_generated": len(agent.output_files) - len(missing),
                "missing_files": missing,
            }
        
        return results
    
    def run_hooks(self) -> Tuple[bool, List[HookExecution]]:
        """Execute quality gate hooks."""
        self._log("\n" + "=" * 60)
        self._log("QUALITY GATE PHASE (Hooks)")
        self._log("=" * 60)
        
        hook_results = []
        all_passed = True
        
        # Priority hooks
        hooks_to_run = [
            ("security_scanner.py", "Security Scanning"),
            ("pre_tool_use.py", "Pre-generation Validation"),
            ("post_tool_use.py", "Post-generation Validation"),
            ("test_enforcer.py", "Test Coverage Enforcement"),
            ("prd_validator.py", "PRD Completeness"),
        ]
        
        for hook_file, hook_name in hooks_to_run:
            hook_path = self.hooks_dir / hook_file
            
            if not hook_path.exists():
                self._log(f"\n✗ {hook_name}: Not found ({hook_file})")
                continue
            
            try:
                # Run the hook
                result = subprocess.run(
                    [sys.executable, str(hook_path), str(self.workspace_root)],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                
                # Parse JSON output
                try:
                    output_json = json.loads(result.stdout)
                except json.JSONDecodeError:
                    output_json = {"status": "error", "message": "Invalid JSON output"}
                
                status = output_json.get("status", "unknown")
                
                self._log(f"\n✓ {hook_name}")
                self._log(f"  Status: {status.upper()}")
                
                if status == "blocked":
                    self._log(f"  ⚠ BLOCKING MERGE")
                    all_passed = False
                elif status == "warning":
                    self._log(f"  ⚠ Warning: Review recommended")
                
                # Log findings
                if "findings" in output_json:
                    findings = output_json["findings"]
                    if isinstance(findings, dict):
                        for level, items in findings.items():
                            if items:
                                self._log(f"    {level}: {len(items)} issue(s)")
                elif "summary" in output_json:
                    summary = output_json["summary"]
                    if isinstance(summary, dict):
                        self._log(f"  Summary: {summary}")
                
                hook_results.append(HookExecution(
                    hook_name=hook_name,
                    status=status,
                    timestamp=datetime.now().isoformat(),
                    findings=output_json,
                ))
            
            except subprocess.TimeoutExpired:
                self._log(f"\n✗ {hook_name}: Timeout")
                all_passed = False
            except Exception as e:
                self._log(f"\n✗ {hook_name}: Error - {e}")
        
        return all_passed, hook_results
    
    def generate_report(
        self,
        agents: List[AgentTask],
        agent_results: Dict[str, Any],
        hook_results: List[HookExecution],
        hooks_passed: bool,
    ) -> Dict[str, Any]:
        """Generate execution report."""
        self._log("\n" + "=" * 60)
        self._log("EXECUTION REPORT")
        self._log("=" * 60)
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "workspace": str(self.workspace_root),
            "agents_planned": len(agents),
            "agents_executed": len(agent_results),
            "hooks_executed": len(hook_results),
            "hooks_passed": hooks_passed,
            "agent_results": agent_results,
            "hook_results": [h.to_dict() for h in hook_results],
            "status": "approved" if hooks_passed else "review_required",
            "execution_log": self.execution_log,
        }
        
        self._log(f"\nAgents Executed: {report['agents_executed']}/{report['agents_planned']}")
        self._log(f"Hooks Passed: {'✓ YES' if hooks_passed else '✗ NO'}")
        self._log(f"Overall Status: {report['status'].upper()}")
        
        self._log("\nNext Steps:")
        if hooks_passed:
            self._log("  1. ✓ All hooks passed - ready to deploy")
            self._log("  2. Run: cd mobile && flutter run")
            self._log("  3. Test all features manually")
            self._log("  4. Commit changes to git")
        else:
            self._log("  1. ✗ Review hook findings above")
            self._log("  2. Fix issues in generated code")
            self._log("  3. Re-run orchestrator")
        
        return report
    
    def run(self) -> int:
        """Main orchestration flow."""
        self._log("=" * 60)
        self._log("ORCHESTRATOR START")
        self._log("=" * 60)
        self._log(f"Workspace: {self.workspace_root}")
        self._log(f"Time: {datetime.now().isoformat()}")
        
        # Step 1: Validate workspace
        self._log("\n[STEP 1] Validating workspace...")
        valid, issues = self.validate_workspace()
        if issues:
            self._log(f"⚠ Issues found:")
            for issue in issues:
                self._log(f"  - {issue}")
        
        # Step 2: Plan agents
        self._log("\n[STEP 2] Planning agent execution...")
        agents = self.plan_agents()
        
        # Step 3: Simulate agent execution
        self._log("\n[STEP 3] Executing agents...")
        agent_results = self.simulate_agents(agents)
        self.agent_results = agent_results
        
        # Step 4: Run quality gates
        self._log("\n[STEP 4] Running quality gates...")
        hooks_passed, hook_results = self.run_hooks()
        self.hook_results = hook_results
        
        # Step 5: Generate report
        self._log("\n[STEP 5] Generating report...")
        report = self.generate_report(agents, agent_results, hook_results, hooks_passed)
        
        # Save report
        report_file = self.ai_dir / "execution_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        self._log(f"\n✓ Report saved to {report_file}")
        
        self._log("\n" + "=" * 60)
        self._log("ORCHESTRATOR END")
        self._log("=" * 60)
        
        return 0 if hooks_passed else 1
    
    def _log(self, message: str = ""):
        """Log a message to console and execution log."""
        print(message)
        self.execution_log.append(message)


def main():
    """Entry point."""
    if len(sys.argv) < 2:
        print("Usage: orchestrator.py <workspace_root>")
        print("Example: orchestrator.py /home/user/ai-flutter-fullstack-blueprint")
        sys.exit(1)
    
    workspace_root = sys.argv[1]
    orchestrator = Orchestrator(workspace_root)
    exit_code = orchestrator.run()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
