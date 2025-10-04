
import unittest
from pathlib import Path
from chatbot.bot import MiniBot, BotConfig

class TestBot(unittest.TestCase):
    def setUp(self):
        self.tmp_memory = Path(__file__).parent / "tmp_memory.json"
        if self.tmp_memory.exists():
            self.tmp_memory.unlink()
        self.bot = MiniBot(BotConfig(memory_path=self.tmp_memory, trace=True))

    def tearDown(self):
        if self.tmp_memory.exists():
            self.tmp_memory.unlink()

    def ask(self, text):
        return self.bot.respond(text)

    def test_greeting_and_name(self):
        r1 = self.ask("hola")
        self.assertIn("MiniBot", r1.reply)
        r2 = self.ask("me llamo saul")
        self.assertIn("Encantado", r2.reply)
        r3 = self.ask("hola")
        self.assertIn("Saul", r3.reply)

    def test_todos_flow(self):
        self.ask("agrega a mi lista comprar leche")
        self.ask("agrega a mi lista practicar flexiones")
        r = self.ask("lista de tareas")
        self.assertIn("1.", r.reply)
        self.assertIn("2.", r.reply)
        r2 = self.ask("borra 1")
        self.assertIn("eliminada", r2.reply.lower())

if __name__ == "__main__":
    unittest.main()
