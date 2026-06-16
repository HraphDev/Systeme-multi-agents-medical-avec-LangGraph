# 🏥 Projet : Système multi-agents médical avec LangGraph

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.2%2B-green)](https://langchain-ai.github.io/langgraph/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-teal)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-red)](https://streamlit.io/)
[![Ollama](https://img.shields.io/badge/Ollama-Cloud%20%7C%20Local-orange)](https://ollama.ai/)

> **Projet académique** – Encadré par **Pr. Khalid El Amraoui**  
> Ce système est un exercice pédagogique et **ne remplace pas une consultation médicale**.

---

## 📌 Description

Ce projet implémente un **workflow multi-agents** pour simuler une **orientation clinique préliminaire**.  
Il repose sur **LangGraph** pour orchestrer les agents, **FastAPI** pour exposer une API, **Streamlit** pour l’interface utilisateur, et **Ollama** (Cloud ou local) comme moteur LLM.

### Agents principaux
- **Supervisor** : orchestre le flux et décide de l’étape suivante.
- **Diagnostic Agent** : pose 5 questions au patient, produit une synthèse clinique préliminaire et une recommandation intermédiaire.
- **Physician Review** : étape *Human‑in‑the‑Loop* où le médecin valide et ajoute un traitement.
- **Report Agent** : génère le rapport final structuré avec disclaimer.

### Fonctionnalités clés
- ✅ 5 questions successives au patient (gérées via interruption LangGraph).
- ✅ Synthèse clinique automatique.
- ✅ Recommandation intermédiaire via un **outil MCP** intégré (règles simples).
- ✅ Revue par un médecin (interruption humaine).
- ✅ Rapport final en format structuré.
- ✅ API REST (FastAPI) et interface utilisateur (Streamlit).
- ✅ Visualisation du graphe dans **LangGraph Studio**.

---

## 🛠️ Technologies utilisées

- **LangChain / LangGraph** – gestion du workflow et des agents.
- **FastAPI** – exposition de l’API.
- **Streamlit** – interface utilisateur.
- **Ollama** – LLM (modèle `llama3.2` ou `gpt-oss:120b` via cloud) – *gratuit*.
- **MCP** – intégration d’outil (recommandation intermédiaire).
- **Python‑dotenv** – gestion des variables d’environnement.

---

## Installation et exécution

### 1. Prérequis
- Python 3.10 ou supérieur
- [Ollama](https://ollama.ai) (pour le mode local) **ou** un compte Ollama Cloud avec une clé API.
- (Optionnel) LangGraph Studio pour visualiser le graphe.

### 2. Cloner le dépôt
```bash
git clone https://github.com/votre-username/medical-multiagent.git
cd medical-multiagent
