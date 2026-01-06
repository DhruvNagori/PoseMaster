import os
import time

class VoiceFeedback:
    def __init__(self, cooldown=4):
        self.last_spoken = ""
        self.last_time = 0
        self.cooldown = cooldown  # seconds

    def speak(self, text):
        if not text:
            return

        now = time.time()

        # Avoid repeating same message too often
        if text == self.last_spoken and (now - self.last_time) < self.cooldown:
            return

        self.last_spoken = text
        self.last_time = now

        os.system(f'say "{text}"')
