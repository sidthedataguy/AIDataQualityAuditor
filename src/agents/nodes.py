import json
import os
from langchain_ollama import OllamaLLM
from src.agents.state import AuditState
from src.governance.rag import GovernanceRAG

llm = OllamaLLM(model="llama3.2:1b")
rag_system = GovernanceRAG("config/rules.json")

def summarizer_node(state: AuditState):
    """Reads Silver-tier JSONs and extracts top priorities."""
    # Use .get() to avoid KeyError
    file_name = state.get('file_name')
    print(f"--- node: Summarizer Agent (Analyzing {file_name}) ---")
    
    silver_dir = "data/output"
    findings_context = ""
    report_types = ['_profile', '_missing', '_duplicates', '_outliers', '_violations']
    
    for report in report_types:
        # Construct the path carefully
        report_file = file_name.replace(".csv", f"{report}.json")
        report_path = os.path.join(silver_dir, report_file)
        
        if os.path.exists(report_path):
            with open(report_path, 'r') as f:
                data = json.load(f)
                findings_context += f"\n{report.upper()} FINDINGS: {json.dumps(data)[:400]}"

    prompt = f"""
    You are a Lead Data Auditor. Review these technical findings from the Silver data layer for {file_name}.
    Identify the 3 most critical anomalies that pose a risk to business decision-making.
    
    SILVER FINDINGS:
    {findings_context}
    
    List the 3 issues clearly.
    """
    
    summary = llm.invoke(prompt)
    
    # Explicitly return the full dictionary to maintain state
    return {
        "file_name": file_name,
        "technical_findings": {"summary": summary},
        "relevant_policies": [],
        "final_audit_report": "",
        "audit_trail": state.get('audit_trail', []) + ["Summarizer Agent: Processed Silver layer"]
    }

def policy_agent_node(state: AuditState):
    file_name = state.get('file_name')
    print(f"--- node: Policy Agent (RAG Lookup for {file_name}) ---")
    
    # Ensure we are getting a STRING
    raw_summary = state.get('technical_findings', {}).get('summary', "")
    
    # If LLM returned a list or object, convert to string
    if isinstance(raw_summary, list):
        summary_text = " ".join(raw_summary)
    else:
        summary_text = str(raw_summary)

    dataset_name = file_name.replace(".csv", "").lower()
    
    # Call the safer RAG function
    retrieved_rules = rag_system.query_rules(summary_text, dataset_name)
    
    # Crucial: Carry forward the previous summary so it's not lost!
    return {
        "file_name": file_name,
        "technical_findings": state.get('technical_findings'), 
        "relevant_policies": retrieved_rules,
        "final_audit_report": "",
        "audit_trail": state.get('audit_trail', []) + ["Policy Agent: Retrieved rules"]
    }

def writer_node(state: AuditState):
    """Generates the final professional Markdown report in the Gold Layer."""
    file_name = state.get('file_name')
    print(f"--- node: Writer Agent (Generating Gold Report for {file_name}) ---")
    
    summary = state['technical_findings'].get('summary', "No summary generated.")
    policies = "\n".join([f"- {p}" for p in state.get('relevant_policies', [])])
    
    report_content = f"""# Data Governance Audit Report: {file_name}

## Executive Summary
{summary}

## Business Policy Alignments
{policies if policies else "No specific policy violations found."}

## Audit Metadata
- **Data Tier:** Gold
- **Engine:** Llama 3.2:1b
- **Audit Trail:** {", ".join(state.get('audit_trail', []))}
"""
    
    report_dir = "data/reports"
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, file_name.replace(".csv", "_AUDIT.md"))
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)
    print(f"📄 Successfully wrote report to: {report_path}")
        
    return {
        **state,
        "final_audit_report": report_content,
        "audit_trail": state.get('audit_trail', []) + ["Writer Agent: Finalized Gold Report"]
    }

def validator_node(state: AuditState):
    print(f"--- node: Validator Agent (Reviewing {state['file_name']}) ---")
    
    report = state['final_audit_report']
    policies = state['relevant_policies']
    
    prompt = f"""
    You are a Senior Data Quality Auditor. Compare the following report against the retrieved policies.
    Does the report accurately address the policy requirements? 
    If yes, respond with 'VALID'. If no, list the missing requirements.
    
    REPORT: {report}
    POLICIES: {policies}
    """
    
    response = llm.invoke(prompt)
    is_valid = "VALID" in response.upper()
    
    return {
        **state,
        "validation_passed": is_valid,
        "audit_trail": state.get('audit_trail', []) + [f"Validator Agent: {'Approved' if is_valid else 'Rejected'}"]
    }