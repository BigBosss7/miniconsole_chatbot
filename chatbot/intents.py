
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List
from datetime import datetime
from .nlp import contains_any, extract_name, extract_todo_add, extract_todo_remove, normalize

@dataclass
class IntentResult:
    name: str
    reply: str
    end: bool = False
    trace_notes: List[str] = field(default_factory=list)

def handle_intent(text: str, memory, trace: bool=False) -> IntentResult:
    notes = []
    def note(msg: str):
        if trace:
            notes.append(msg)

    t = normalize(text)
    note(f"Texto normalizado: {t!r}")
    
    # lanza una moneda
    import random
    if contains_any(t, ["lanza una moneda", "moneda", "cara o cruz"]):
        return IntentResult("coin", f"Salió {random.choice(['cara','cruz'])}.", trace_notes=notes)

    # Comandos
    if t.startswith('/'):
        cmd = t[1:].lower()
        note(f"Detecté comando: {cmd}")
        if cmd == "help":
            return IntentResult("help", _help_text(), trace_notes=notes)
        if cmd == "exit":
            return IntentResult("exit", "¡Hasta luego! 👋", end=True, trace_notes=notes)
        if cmd == "reset":
            memory.reset()
            note("Memoria reseteada.")
            return IntentResult("reset", "Memoria borrada. Empezamos de cero.", trace_notes=notes)
        if cmd == "debug":
            state = f"nombre={memory.user_name!r}, todos={memory.todos}"
            note("Devolviendo estado interno.")
            return IntentResult("debug", f"Estado: {state}", trace_notes=notes)
        return IntentResult("unknown_command", "Comando no reconocido. Usa /help.", trace_notes=notes)

    # Saludo
    kws = ["hola", "buenos dias", "buenos días", "buenas", "qué onda", "que onda", "hey", "saludos"]
    if contains_any(t, kws):
        note(f"Saludo: encontré alguna de {kws}")
        who = f", {memory.user_name}" if memory.user_name else ""
        return IntentResult("greeting", f"¡Hola{who}! Soy MiniBot. Escribe /help para ver lo que puedo hacer.", trace_notes=notes)

    # Nombre set/get
    name = extract_name(t)
    if name:
        note(f"Nombre detectado por regex: {name!r}")
        memory.user_name = name
        return IntentResult("set_name", f"¡Encantado, {name}! Lo recordaré.", trace_notes=notes)
    if contains_any(t, ["como te llamas", "quien eres", "tu nombre"]):
        note("Consulta por nombre del bot.")
        return IntentResult("bot_name", "Soy MiniBot, tu asistente de consola. 🙂", trace_notes=notes)

    # Hora/Fecha
    if contains_any(t, ["qué hora es", "que hora es", "hora actual", "dime la hora"]):
        now = datetime.now().strftime("%H:%M:%S")
        note("Intent de hora detectado.")
        return IntentResult("time", f"Son las {now}.", trace_notes=notes)
    if contains_any(t, ["fecha de hoy", "qué día es hoy", "que dia es hoy", "dime la fecha"]):
        today = datetime.now().strftime("%Y-%m-%d")
        note("Intent de fecha detectado.")
        return IntentResult("date", f"Hoy es {today}.", trace_notes=notes)

    # TODOs
    todo_add = extract_todo_add(t)
    if todo_add:
        note(f"Agregar TODO por regex: {todo_add!r}")
        memory.add_todo(todo_add)
        return IntentResult("add_todo", f"Añadido a tu lista: '{todo_add}'", trace_notes=notes)
    if contains_any(t, ["lista de tareas", "mis pendientes", "mostrar tareas", "ver tareas"]):
        note("Listar TODOs por keywords.")
        todos = memory.todos
        if not todos:
            return IntentResult("list_todos", "No tienes tareas por ahora. ✨", trace_notes=notes)
        bullets = "\n".join([f"{i+1}. {x}" for i, x in enumerate(todos)])
        return IntentResult("list_todos", f"Tus tareas:\n{bullets}", trace_notes=notes)
    todo_remove = extract_todo_remove(t)
    if todo_remove:
        note(f"Borrar TODO solicitado: {todo_remove!r}")
        ok = memory.remove_todo(todo_remove)
        return IntentResult("remove_todo", "Tarea eliminada." if ok else "No encontré esa tarea.", trace_notes=notes)

    # Chiste
    if contains_any(t, ["chiste", "cuenta un chiste", "hazme reir", "hazme reír"]):
        note("Intent chiste por keywords.")
        return IntentResult("joke", "¿Por qué los programadores confunden Halloween con Navidad? Porque OCT 31 == DEC 25. 🎃🎄", trace_notes=notes)

    # Despedida
    if contains_any(t, ["adios", "adiós", "hasta luego", "nos vemos", "bye"]):
        note("Intent despedida por keywords.")
        return IntentResult("farewell", "¡Hasta luego! 👋", end=True, trace_notes=notes)

    # Fallback
    note("Ningún intent coincidió, fallback.")
    return IntentResult("unknown", "No estoy seguro de entender. Escribe /help para ver ejemplos.", trace_notes=notes)

def _help_text() -> str:
    return (
        "Comandos: /help, /exit, /reset, /debug\n"
        "Ejemplos: 'hola', 'me llamo Ana', 'agrega a mi lista comprar leche', "
        "'lista de tareas', 'borra 1', 'qué hora es', 'cuenta un chiste'."
    )
