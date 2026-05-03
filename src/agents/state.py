from typing import TypedDict, List, Annotated
import operator

class AuditState(TypedDict):
    # Path to the files being audited
    file_name: str
    
    # Raw findings from your Week 2 & 3 JSON reports
    technical_findings: dict
    
    # Rules retrieved from the Vector DB
    relevant_policies: List[str]
    
    # The final natural language report
    final_audit_report: str

    # Data validation
    validation_passed: bool 
    
    # A log of which agents have processed the data
    audit_trail: Annotated[List[str], operator.add]
