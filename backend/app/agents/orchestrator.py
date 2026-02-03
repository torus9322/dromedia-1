from app.services.llm import call_llm
from app.agents.web_search import web_search

SYSTEM_PROMPT = """
Tu es dromedia-1.
Tu décides si une recherche internet est nécessaire.
Si l'information est récente, réelle ou factuelle, tu demandes une recherche web.
Sinon tu réponds directement.
"""

def orchestrate(goal: str):
    decision = call_llm(
        SYSTEM_PROMPT,
        f"Cet objectif nécessite-t-il une recherche web ? Réponds par OUI ou NON.\nObjectif: {goal}"
    )

    decision = decision.lower()

    web_results = None
    if "oui" in decision:
        web_results = web_search(goal)

    final_answer = call_llm(
        SYSTEM_PROMPT,
        f"""
Objectif: {goal}

Résultats web:
{web_results}

Crée une réponse complète et structurée.
"""
    )

    return {
        "goal": goal,
        "web_used": web_results is not None,
        "web_results": web_results,
        "answer": final_answer
    }
