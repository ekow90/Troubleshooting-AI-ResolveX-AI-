# pipeline/chat_engine.py
from pipeline.troubleshoot import get_answer, incrementally_learn
from utils.logger import get_logger

logger = get_logger("chat_engine")

# Assistant identity
ASSISTANT_NAME = "Nexa"

class ChatEngine:
    def __init__(self, memory_size=3):
        self.history = []
        self.memory_size = memory_size

    def _add_history(self, role, text):
        self.history.append((role, text))
        # cap memory length
        if len(self.history) > self.memory_size * 2:
            self.history = self.history[-self.memory_size*2:]

    def handle_message(self, user_text):
        self._add_history("user", user_text)
        res = get_answer(user_text, top_k=1, threshold=0.5)
        if not res["known"]:
            # ask user to teach (in UI this should be a friendly prompt)
            return {"assistant": ASSISTANT_NAME, "reply": "I don't know this yet. Can you provide the correct solution so I can learn?", "learn": True, "similarity": res["similarity"]}
        else:
            self._add_history("bot", res["answer"])
            return {"assistant": ASSISTANT_NAME, "reply": res["answer"], "learn": False, "similarity": res["similarity"]}
    
    def teach(self, problem_text, solution_text):
        ok = incrementally_learn(problem_text, solution_text)
        if ok:
            self._add_history("user", f"teach:{problem_text}")
            self._add_history("bot", f"learned:{solution_text}")
            return {"assistant": ASSISTANT_NAME, "status": "learned"}
        return {"status": "failed"}
