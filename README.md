# ✅ TASKFLOW-AI

Gestionnaire de tâches intelligent développé en **Python** et **Streamlit**, disponible en version terminal et en interface web, avec un assistant IA intégré pour découper vos objectifs en sous-tâches.

## ✨ Fonctionnalités

- **Interface web interactive (`web_app.py`)** : ajout, validation et suppression des tâches en un clic.
- **Application terminal (`app.py`)** : gestion complète en ligne de commande.
- **Assistant IA intégré** : génération automatique de sous-tâches priorisées à partir d'un grand objectif.
- **Tri intelligent** : classement automatique par statut, priorité (`P3` haute, `P2` moyenne, `P1` basse) et date d'échéance.
- **Sauvegarde locale (`tasks.json`)** : persistance automatique partagée entre le terminal et le navigateur.

## 🚀 Installation et lancement

1. **Cloner le dépôt**
   ```bash
   git clone https://github.com
   cd TASKFLOW-AI
   ```

2. **Installer Streamlit**
   ```bash
   pip install streamlit
   ```

3. **Lancer l'interface web**
   ```bash
   streamlit run web_app.py
   ```
   *(Ou lancer la version console avec `python app.py`)*

## 📁 Structure du projet

- `web_app.py` : Interface web Streamlit et assistant de découpage IA.
- `app.py` : Version en ligne de commande (CLI).
- `tasks.json` : Fichier de stockage des tâches.
-https://taskflow-ai-u6ajfm4itcvm8qbx4enwbw.streamlit.app/
