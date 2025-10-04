
import re
import unicodedata

_WS = re.compile(r"\s+")

def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.strip()
    text = _WS.sub(" ", text)
    return text

def contains_any(text: str, keywords):
    t = text.lower()
    return any(k in t for k in keywords)

def extract_name(text: str) -> str | None:
    m = re.search(r"(me llamo|mi nombre es|soy)\s+([a-záéíóúñü]+(?:\s+[a-záéíóúñü]+)*)", text, re.I)
    if m:
        return m.group(2).strip().title()
    return None

def extract_todo_add(text: str) -> str | None:
    m = re.search(r"(agrega|añade|sum[aé]|agregar|añadir)(?:\s+a\s+mi\s+lista|\s+a\s+tareas|)?\s+(.*)", text, re.I)
    if m:
        return m.group(2).strip()
    m2 = re.search(r"(?:para\s+)?tarea\s*:\s*(.*)", text, re.I)
    return m2.group(1).strip() if m2 else None

def extract_todo_remove(text: str) -> str | None:
    m = re.search(r"(borra|elimina|quita)(?:\s+tarea|)?\s+(.*)", text, re.I)
    if m:
        return m.group(2).strip()
    return None
