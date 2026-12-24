import json
from pathlib import Path
import streamlit as st

TASKS_FILE = Path("tasks.json")

def load_tasks() -> list[dict]:
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    return []

def save_tasks(tasks: list[dict]) -> None:
    TASKS_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

def generer_sous_taches_ia(objectif: str) -> list[dict]:
    texte = objectif.lower()
    if any(m in texte for m in ["examen", "réviser", "cours", "étudier", "devoir"]):
        etapes = [
            (f"Rassembler les cours et fiches pour : {objectif}", 3),
            (f"Faire un résumé des points clés ({objectif})", 3),
            (f"S'entraîner avec des exercices pratiques ({objectif})", 2),
            (f"Relire les erreurs et points difficiles ({objectif})", 2),
        ]
    elif any(m in texte for m in ["site", "app", "projet", "code", "python", "programme"]):
        etapes = [
            (f"Définir les fonctionnalités principales de : {objectif}", 3),
            (f"Créer la structure de base du projet ({objectif})", 3),
            (f"Tester et corriger les bugs ({objectif})", 2),
            (f"Finaliser et documenter ({objectif})", 1),
        ]
    else:
        etapes = [
            (f"Clarifier le résultat attendu pour : {objectif}", 3),
            (f"Lister le matériel ou les infos nécessaires ({objectif})", 2),
            (f"Réaliser la première étape concrète ({objectif})", 3),
            (f"Vérifier et finaliser : {objectif}", 1),
        ]
    return [
        {"title": titre, "priority": prio, "due_date": None, "done": False}
        for titre, prio in etapes
    ]

st.set_page_config(page_title="TASKFLOW-AI", page_icon="✅")
st.title("✅ TASKFLOW-AI")
st.caption("Gestionnaire de tâches intelligent connecté à tasks.json")

tasks = load_tasks()

with st.expander("✨ Assistant IA : Découper un objectif en sous-tâches", expanded=True):
    objectif = st.text_input(
        "Décrivez un grand objectif",
        placeholder="Ex : Préparer mon examen de Python",
    )
    if st.button("Générer les sous-tâches avec l'IA"):
        if objectif.strip():
            nouvelles = generer_sous_taches_ia(objectif.strip())
            tasks.extend(nouvelles)
            save_tasks(tasks)
            st.success(f"{len(nouvelles)} sous-tâches ajoutées automatiquement !")
            st.rerun()
        else:
            st.warning("Écrivez d'abord un objectif.")

with st.form("ajout_tache", clear_on_submit=True):
    st.subheader("Nouvelle tâche manuelle")
    title = st.text_input("Titre de la tâche")
    col1, col2 = st.columns(2)
    with col1:
        priority = st.selectbox(
            "Priorité",
(3, 2, 1),            format_func=lambda p: {3: "Haute (P3)", 2: "Moyenne (P2)", 1: "Basse (P1)"}[p],
        )
    with col2:
        due_date = st.text_input("Date limite (AAAA-MM-JJ)", placeholder="2026-12-30")
    if st.form_submit_button("Ajouter"):
        if title.strip():
            tasks.append({
                "title": title.strip(),
                "priority": priority,
                "due_date": due_date.strip() or None,
                "done": False,
            })
            save_tasks(tasks)
            st.rerun()
        else:
            st.warning("Veuillez entrer un titre.")

st.divider()
st.subheader("Vos tâches")

if not tasks:
    st.info("Aucune tâche enregistrée.")
else:
    sorted_indices = sorted(
        range(len(tasks)),
        key=lambda i: (
            tasks[i].get("done", False),
            -tasks[i].get("priority", 1),
            tasks[i].get("due_date") or "9999-12-31",
        ),
    )
    for idx in sorted_indices:
        task = tasks[idx]
        c1, c2, c3 = st.columns([0.1, 0.75, 0.15])
        checked = c1.checkbox("", value=task.get("done", False), key=f"done_{idx}")
        if checked != task.get("done", False):
            tasks[idx]["done"] = checked
            save_tasks(tasks)
            st.rerun()

        label = f"**{task.get('title', '')}** (P{task.get('priority', 1)})"
        if task.get("due_date"):
            label += f" — échéance : `{task['due_date']}`"
        if task.get("done"):
            label = f"~~{label}~~"
        c2.markdown(label)

        if c3.button("🗑️", key=f"del_{idx}"):
            tasks.pop(idx)
            save_tasks(tasks)
            st.rerun()