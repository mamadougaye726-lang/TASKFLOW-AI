from datetime import date
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks() -> list[dict]:
  if not DATA_FILE.exists():
    return []
  return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict]) -> None:
  DATA_FILE.write_text(
      json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8"
  )


def compute_score(task: dict) -> int:
  if task["done"]:
    return -1
  score = task["priority"] * 10
  if task.get("due"):
    days_left = (date.fromisoformat(task["due"]) - date.today()).days
    if days_left <= 0:
      score += 30
    elif days_left <= 2:
      score += 20
    elif days_left <= 7:
      score += 10
  return score


def add_task(tasks: list[dict]) -> None:
  title = input("Titre de la tâche : ").strip()
  if not title:
    print("Titre vide, ajout annulé.")
    return
  raw_prio = input("Priorité (1 = basse, 2 = moyenne, 3 = haute) : ").strip()
  priority = int(raw_prio) if raw_prio in {"1", "2", "3"} else 2
  due = input("Échéance AAAA-MM-JJ (optionnel) : ").strip()
  if due:
    try:
      date.fromisoformat(due)
    except ValueError:
      print("Format de date invalide, échéance ignorée.")
      due = ""
  tasks.append(
      {"title": title, "priority": priority, "due": due, "done": False}
  )
  save_tasks(tasks)
  print("Tâche ajoutée.")


def list_tasks(tasks: list[dict]) -> None:
  if not tasks:
    print("Aucune tâche enregistrée.")
    return
  ordered = sorted(
      enumerate(tasks), key=lambda item: compute_score(item[1]), reverse=True
  )
  for idx, task in ordered:
    status = "x" if task["done"] else " "
    due_txt = f" | échéance : {task['due']}" if task["due"] else ""
    print(
        f"{idx + 1}. [{status}] {task['title']} (P{task['priority']}{due_txt})"
    )


def complete_task(tasks: list[dict]) -> None:
  list_tasks(tasks)
  choice = input("Numéro de la tâche terminée : ").strip()
  if not choice.isdigit():
    return
  index = int(choice) - 1
  if 0 <= index < len(tasks):
    tasks[index]["done"] = True
    save_tasks(tasks)
    print("Tâche marquée comme terminée.")
def delete_task(tasks: list[dict]) -> None:
    if not tasks:
        print("Aucune tâche à supprimer.")
        return
    list_tasks(tasks)
    choice = input("Numéro de la tâche à supprimer : ").strip()
    if not choice.isdigit():
        print("Numéro invalide.")
        return
    index = int(choice) - 1
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Tâche supprimée : {removed['title']}")
    else:
        print("Numéro invalide.")

def main() -> None:
    tasks = load_tasks()
    while True:
        print(
            "\n--- TASKFLOW-AI ---\n"
            "1. Ajouter  2. Voir (tri intelligent)  3. Terminer  4. Supprimer  5. Quitter"
        )
        action = input("Choix : ").strip()
        if action == "1":
            add_task(tasks)
        elif action == "2":
            list_tasks(tasks)
        elif action == "3":
            complete_task(tasks)
        elif action == "4":
            delete_task(tasks)
        elif action == "5":
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()