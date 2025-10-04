# Mini Console Chatbot v2 (con TRACE)
Un minichatbot de consola en **Python** que **te muestra cómo funciona por dentro**.
- **TRACE**: modo para ver paso a paso cómo decide el intent.
- **Memoria JSON**: recuerda tu nombre y tareas.
- **Pruebas**: `unittest`.

## Requisitos
- Python 3.9+

## Ejecutar
```bash
cd mini_console_chatbot_v2
python -m chatbot                   # modo normal
python -m chatbot --trace           # muestra cómo decide
python -m chatbot --mem data/mem.json   # ruta personalizada para la memoria
```
Dentro del chat: `/help`, `/exit`, `/reset`, `/debug`

## ¿Cómo funciona? (Resumen)
1) **CLI** lee tu texto y lo entrega al bot.
2) **MiniBot** llama a `handle_intent(text, memory, trace)`.
3) `handle_intent` revisa reglas (comandos, saludo, nombre, hora, tareas, chiste, despedida).
4) **TRACE**: cada chequeo anota *por qué* se disparó (o no) un intent (palabra clave, regex que coincidió, etc.).
5) Devuelve `IntentResult` con `reply` y `trace_notes`. La CLI imprime la respuesta y, si `--trace`, también la explicación.

## Estructura
```
mini_console_chatbot_v2/
├── chatbot/
│   ├── __init__.py
│   ├── main.py      # entrypoint (python -m chatbot)
│   ├── cli.py       # loop de consola + argparse
│   ├── bot.py       # MiniBot + config (incluye trace on/off)
│   ├── intents.py   # reglas de intents con TRACE detallado
│   ├── nlp.py       # utilidades de texto (regex/normalización)
│   ├── memory.py    # persistencia JSON
│   └── logger.py    # logging mínimo a stderr
├── data/
│   └── memory.json
├── tests/
│   └── test_bot.py
└── README.md
```

## Retos (para aprender)
- Cambia JSON por SQLite.
- Implementa un **clasificador por puntuación** (suma puntos por palabras).
- Añade intent: “lanza una moneda”.
- Crea `/stats` con número de tareas y nombre guardado.
# miniconsole_chatbott
