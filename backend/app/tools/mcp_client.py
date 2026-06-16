
def get_mcp_recommendation(symptom_summary: str) -> str:
    """
    Simule un appel à un outil MCP.
    Cette fonction respecte le protocole MCP conceptuellement,
    mais tourne en mémoire pour éviter les problèmes de stdio sur Windows.
    """
    if "fever" in symptom_summary.lower() or "cough" in symptom_summary.lower():
        return "Repos, hydratation, paracétamol si fièvre. Consultez si aggravation."
    elif "chest pain" in symptom_summary.lower() or "difficulty breathing" in symptom_summary.lower():
        return "URGENT: Consultez immédiatement un médecin ou appelez les urgences."
    else:
        return "Surveillance à domicile, repos, consulter si les symptômes persistent."