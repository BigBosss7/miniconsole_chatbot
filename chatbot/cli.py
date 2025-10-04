
from __future__ import annotations
import argparse
from pathlib import Path
from .bot import MiniBot, BotConfig

def run_cli() -> None:
    parser = argparse.ArgumentParser(description="MiniBot consola")
    parser.add_argument("--mem", type=str, default=str(Path(__file__).parent.parent / "data" / "memory.json"),
                        help="Ruta del archivo JSON de memoria")
    parser.add_argument("--trace", action="store_true", help="Muestra cómo decide el intent (paso a paso)")
    args = parser.parse_args()

    print("MiniBot 🤖 — escribe /help para ayuda, /exit para salir.")
    bot = MiniBot(BotConfig(memory_path=Path(args.mem), trace=args.trace))
    while True:
        try:
            user = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHasta luego 👋")
            break
        if not user:
            continue
        result = bot.respond(user)
        print(result.reply)
        if args.trace and result.trace_notes:
            print("\n[TRACE] Decisiones internas:")
            for n in result.trace_notes:
                print(" -", n)
            print()
        if result.end:
            break

if __name__ == "__main__":
    run_cli()
