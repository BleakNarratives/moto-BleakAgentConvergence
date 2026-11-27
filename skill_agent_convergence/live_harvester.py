import logging


import json
import sys

def harvest_code_changes(changes_data):
    """Extract reusable patterns from code changes"""
    snippets = []
    for change in changes_data:
        if "function" in change:
            snippets.append({
                "type": "function",
                "code": change,
                "category": "reusable_function",
                "complexity": "medium"
            })
        elif "class" in change:
            snippets.append({
                "type": "class", 
                "code": change,
                "category": "oop_pattern",
                "complexity": "high"
            })
        else:
            snippets.append({
                "type": "snippet",
                "code": change,
                "category": "utility",
                "complexity": "low"
            })
    return snippets

if __name__ == "__main__":
    changes_json = sys.argv[1] if len(sys.argv) > 1 else "[]"
    changes_data = json.loads(changes_json)
    result = harvest_code_changes(changes_data)
    logging.info(json.dumps(result))
