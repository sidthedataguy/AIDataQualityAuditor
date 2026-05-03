import json

class GovernanceRAG:
    def __init__(self, rules_path):
        # Load rules from your existing JSON file[cite: 2]
        try:
            with open(rules_path, 'r') as f:
                self.rules = json.load(f)
            print(f"✅ RAG: Loaded {len(self.rules)} rules from {rules_path}")
        except Exception as e:
            print(f"⚠️ RAG: Failed to load rules: {e}")
            self.rules = []

    def query_rules(self, query_text, dataset_name):
        """A simple but effective keyword-based retriever."""
        print(f"🔍 RAG: Searching rules for {dataset_name}...")
        
        # 1. Filter by dataset name
        relevant_rules = [r for r in self.rules if r['dataset'].lower() == dataset_name.lower()]
        
        # 2. Simple keyword matching with the technical summary
        query_words = set(query_text.lower().split())
        scored_rules = []
        
        for rule in relevant_rules:
            rule_text = f"{rule['column']} {rule['rule']} {rule['description']}".lower()
            # Count how many summary words appear in the rule description
            score = sum(1 for word in query_words if word in rule_text)
            scored_rules.append((score, rule))
        
        # Sort by score and take top 2[cite: 1]
        scored_rules.sort(key=lambda x: x[0], reverse=True)
        top_rules = [f"Column: {r[1]['column']} | Rule: {r[1]['rule']}" for r in scored_rules[:2]]
        
        print(f"🎯 RAG: Found {len(top_rules)} matching rules.")
        return top_rules