
"""
Helper functions for citation formatting and answer building.
"""

def format_answer(hits, user_msg):
    if not hits:
        return "I couldn’t find that in the policy.", []
    # Simple answer: return first hit's text
    answer = hits[0]["text"].strip()
    cites = [f"p.{h['page']}" for h in hits]
    return answer, cites
