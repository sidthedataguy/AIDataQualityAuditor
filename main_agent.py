import os
from src.agents.state import AuditState
from src.agents.nodes import summarizer_node, policy_agent_node, writer_node

def run_batch_audit():
    # 1. Setup Environment
    silver_dir = "data/output"
    gold_dir = "data/reports"
    os.makedirs(gold_dir, exist_ok=True)

    # 2. Identify unique datasets by finding all profile JSONs in the Silver Layer
    files_to_audit = [f.replace("_profile.json", ".csv") 
                      for f in os.listdir(silver_dir) 
                      if f.endswith("_profile.json")]

    if not files_to_audit:
        print("⚠️ No Silver-tier data found in data/output. Please run app.py first.")
        return

    print(f"📂 Found {len(files_to_audit)} datasets in the Silver Layer.\n")

    for target_file in files_to_audit:
        print(f"🚀 [GOLD LAYER PROCESS] Starting Agentic Audit: {target_file}")
        
        # 3. Initialize the State for this specific file
        initial_state = AuditState(
            file_name=target_file,
            technical_findings={},
            relevant_policies=[],
            final_audit_report="",
            audit_trail=[]
        )

        try:
            # 1. STEP 1: Summarize Technical Findings (Node 1)
            # Input: initial_state -> Output: state_after_summary
            state_after_summary = summarizer_node(initial_state)
            
            # 2. STEP 2: Retrieve Governance Rules via RAG (Node 2)
            # Input: state_after_summary -> Output: state_after_policy
            state_after_policy = policy_agent_node(state_after_summary)
            
            # 3. STEP 3: Write the Final Markdown Report (Node 3)
            # Input: state_after_policy -> Output: final_state
            final_state = writer_node(state_after_policy)
            
            # 4. Display Results in Terminal
            print(f"\n--- 📝 AUDIT SUMMARY FOR {target_file} ---")
            print(final_state['technical_findings'].get('summary'))

            print("\n--- ⚖️ APPLICABLE GOVERNANCE RULES ---")
            if final_state['relevant_policies']:
                for rule in final_state['relevant_policies']:
                    print(f"-> {rule}")
            else:
                print("-> No specific governance rules found in RAG for this dataset.")
                
            print(f"\n✅ Gold Report saved: data/reports/{target_file.replace('.csv', '_AUDIT.md')}")
            print(f"Audit Trail: {final_state['audit_trail']}")
            print("-" * 60 + "\n")
            
        except Exception as e:
            print(f"❌ Failed to audit {target_file}: {e}")
if __name__ == "__main__":
    run_batch_audit()